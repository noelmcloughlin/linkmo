"""The generated project runs: its own tests pass, and its command line and API answer alike.

These tests run the project with LINKMO_TEST_PYTHON, the way its own `just test` would
with uv, and are skipped without it.
"""

from __future__ import annotations

import io
import json
import re
import shutil
import subprocess
import tarfile
import textwrap
import warnings
from pathlib import Path

import pytest

from tests import helpers as h
from tests.conftest import needs_project_python

pytestmark = needs_project_python


@pytest.fixture(scope="module")
def pets_project(tmp_path_factory, sidecar_template) -> Path:
    """A pets project after its owner has named the classes and filled in the count table."""
    host = h.make_host(tmp_path_factory.mktemp("project"), sidecar_template)
    h.render_linkmo(host)
    project = host / "pets-linkmo"
    (project / "exposure.yaml").write_text(h.PETS_EXPOSURE, encoding="utf-8")
    shutil.copy2(h.PETS / "expected_counts.yaml", project / "tests" / "expected_counts.yaml")
    shutil.copytree(h.PETS / "mappings", project / "mappings")
    for recipe in ("gen-openapi", "gen-ui-config"):
        result = h.run_just(project, recipe)
        assert result.returncode == 0, result.stderr
    return project


def _passed(output: str) -> int:
    match = re.search(r"(\d+) passed", output)
    return int(match.group(1)) if match else 0


def test_the_generated_tests_pass(pets_project):
    result = h.run_just(pets_project, "test", "-q", "-p", "no:cacheprovider")
    assert result.returncode == 0, result.stdout[-3000:] + result.stderr[-2000:]
    cases = len(h.yaml.safe_load((h.PETS / "expected_counts.yaml").read_text(encoding="utf-8"))["cases"])
    # Each case runs once for its count, and once to check that the command line and the API
    # agree.
    assert _passed(result.stdout) >= 2 * cases
    assert " skipped" not in result.stdout.splitlines()[-1]


def test_the_cli_and_the_api_answer_a_filter_identically(pets_project):
    cli = h.run_project(pets_project, "-m", "pets_linkmo", "animal", "--species", "dog", "--vaccinated")
    assert cli.returncode == 0, cli.stderr
    api = h.run_project(
        pets_project,
        "-c",
        textwrap.dedent(
            """
            import json
            from fastapi.testclient import TestClient
            from pets_linkmo.server import app
            with TestClient(app) as client:
                print(json.dumps(client.get("/animal", params={"species": "dog", "vaccinated": "true"}).json()))
            """
        ),
    )
    assert api.returncode == 0, api.stderr
    from_cli, from_api = json.loads(cli.stdout), json.loads(api.stdout)
    assert from_cli == from_api
    assert from_cli["count"] == 4
    assert {item["id"] for item in from_cli["items"]} == {"rex", "biscuit", "max", "duke"}


def test_the_recipes_run_from_the_host_root(pets_project):
    assert (pets_project / "docs" / "openapi.json").is_file()
    contract = json.loads((pets_project / "docs" / "openapi.json").read_text(encoding="utf-8"))
    assert contract["openapi"] == "3.1.0"
    assert set(contract["paths"]) == {"/animal", "/dog", "/cat", "/person", "/shelter", "/summary"}
    entities = json.loads((pets_project / "ui" / "entities.json").read_text(encoding="utf-8"))
    assert [e["key"] for e in entities["endpoints"]] == ["animal", "dog", "cat", "person", "shelter"]
    assert entities["endpoints"][3]["label"] == "People"
    exposure = h.run_just(pets_project, "exposure")
    assert exposure.returncode == 0 and "Dog:" in exposure.stdout


@pytest.mark.skipif(not h.tool("sssom"), reason="sssom is not installed beside LINKMO_TEST_PYTHON")
def test_the_sssom_recipe_validates_each_mapping_file(pets_project, tmp_path):
    good = h.run_just(pets_project, "validate-sssom")
    assert good.returncode == 0, good.stderr
    assert "sssom validate mappings/pets.sssom.tsv" in good.stdout
    broken = tmp_path / "broken"
    broken.mkdir()
    (broken / "broken.sssom.tsv").write_text(
        "# curie_map:\n#   pets: https://example.org/pets/\n# mapping_set_id: https://example.org/x\n"
        "subject_id\tpredicate_id\tobject_id\tmapping_justification\n"
        "pets:Dog\tskos:exactMatch\twd:Q144\tsemapv:ManualMappingCuration\n",
        encoding="utf-8",
    )
    assert h.run_just(pets_project, "validate-sssom", str(broken)).returncode != 0


@pytest.mark.skipif(not (h.tool("datasette") and h.tool("gen-doc")), reason="the browse and docs tools are not installed")
def test_the_browse_build_holds_every_record_in_its_tables(pets_project):
    import sqlite3

    result = h.run_just(pets_project, "build-browse")
    assert result.returncode == 0, result.stderr
    assert "refused" not in result.stdout and "do not exist" not in result.stdout
    assert "with no column" not in result.stdout, result.stdout
    database = pets_project / "browse" / "pets.sqlite"
    metadata = h.yaml.safe_load((pets_project / "browse" / "metadata.yaml").read_text(encoding="utf-8"))
    with sqlite3.connect(database) as connection:
        def rows(table: str) -> int:
            return connection.execute(f'select count(*) from "{table}"').fetchone()[0]

        # A table holds its class's records and its subclasses': 15 animals, 24 named things.
        assert (rows("Dog"), rows("Cat"), rows("Animal"), rows("NamedThing")) == (6, 5, 15, 24)
        assert rows("Animal_friends") == 5
        found = connection.execute(
            """select id from "Animal" where rowid in (select rowid from "Animal_fts" where "Animal_fts" match 'whiskers')"""
        ).fetchall()
        assert found == [("whiskers",)]
        # A slot with an alias is a column under its alias.
        assert connection.execute("""select chip from "Animal" where id = 'rex'""").fetchone() == ("IE-0001",)
    tables = metadata["databases"]["pets"]["tables"]
    assert tables["Animal"]["label_column"] == "name"
    assert "species" in tables["Animal"]["facets"]


@pytest.mark.skipif(not h.tool("gen-doc"), reason="gen-doc is not installed beside LINKMO_TEST_PYTHON")
def test_gen_doc_renders_each_class_page_with_its_example(pets_project):
    result = h.run_just(pets_project, "gen-doc")
    assert result.returncode == 0, result.stderr
    assert "validated 5 examples, 0 failed" in result.stdout
    page = (pets_project / "docs" / "elements" / "Dog.md").read_text(encoding="utf-8")
    assert "## Examples" in page and "### Example: Dog-bella" in page


def test_the_derived_exposure_is_the_root_class_collections(tmp_path, sidecar_template):
    host = h.make_host(tmp_path, sidecar_template)
    h.render_linkmo(host)
    project = host / "pets-linkmo"
    derived = h.run_project(project, "-m", "pets_linkmo.exposure")
    assert derived.returncode == 0, derived.stderr
    assert "3 classes, derived from the root class; root class: Registry" in derived.stdout
    assert [line.split(":")[0].strip() for line in derived.stdout.splitlines() if line.startswith("  ") and line.endswith(":")] == [
        "Animal",
        "Person",
        "Shelter",
    ]
    excluding = tmp_path / "exclude.yaml"
    excluding.write_text("generator_args:\n  openapi:\n    exclude:\n      classes: [Shelter]\n", encoding="utf-8")
    env = h.project_env(project) | {"PETS_LINKMO_EXPOSURE": str(excluding)}

    def count(command: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [h.PROJECT_PYTHON, "-m", "pets_linkmo", command, "--count"], cwd=project, env=env, capture_output=True, text=True
        )

    assert count("animal").stdout.strip() == "15"
    assert count("person").stdout.strip() == "5"
    assert count("shelter").returncode == 2 and "No such command" in count("shelter").stderr
    # The generated tests pass on the derived exposure too, with an empty count table.
    result = h.run_project(project, "-m", "pytest", "-q", "-p", "no:cacheprovider")
    assert result.returncode == 0, result.stdout[-3000:]


@pytest.fixture(scope="module")
def plain_project(tmp_path_factory) -> Path:
    """A pets project in a host with no sidecar, whose schema is in a folder of its own."""
    host = h.make_plain_host(tmp_path_factory.mktemp("plain"))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        h.render_linkmo(host, {"schema_path": "model/pets.yaml"})
    return host / "pets-linkmo"


def test_a_host_without_a_sidecar_runs_on_a_datamodel_of_its_own(plain_project):
    datamodel = plain_project / "src" / "pets_linkmo" / "pets_pydantic.py"
    assert datamodel.is_file(), "the copy step wrote no datamodel"
    count = h.run_project(plain_project, "-m", "pets_linkmo", "animal", "--count")
    assert count.returncode == 0 and count.stdout.strip() == "15", count.stderr
    result = h.run_project(plain_project, "-m", "pytest", "-q", "-p", "no:cacheprovider")
    assert result.returncode == 0, result.stdout[-3000:]
    # The recipe replaces the file, as it must after the schema changes.
    datamodel.write_text("# out of date\n", encoding="utf-8")
    result = h.run_just(plain_project, "gen-datamodel")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "wrote pets-linkmo/src/pets_linkmo/pets_pydantic.py with gen-pydantic" in result.stdout
    assert "class Animal(" in datamodel.read_text(encoding="utf-8")


def test_a_data_directory_that_does_not_exist_holds_no_records(plain_project, tmp_path):
    result = _run_with_data(plain_project, tmp_path / "not-yet", "animal")
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout) == {"items": [], "count": 0, "validation_errors": []}
    assert "does not exist, so there are no records" in result.stderr


def test_a_default_label_keeps_capitals_and_leaves_a_mass_noun_alone(pets_project):
    cases = {
        ("AiTask", "A task, such as summarization, performed by an AI."): "AI Tasks",
        # A word the text also writes in lower case is not an acronym.
        ("NoteLog", "NOTE: a log of each note."): "Note Logs",
        ("LLMIntrinsic", ""): "LLM Intrinsics",
        ("RiskTaxonomy", ""): "Risk Taxonomies",
        ("Documentation", "Documented information."): "Documentation",
    }
    script = "from pets_linkmo.exposure import default_label\n" + "".join(
        f"print(default_label({name!r}, {text!r}))\n" for name, text in cases
    )
    result = h.run_project(pets_project, "-c", script)
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == list(cases.values())


SOURCE_EXPOSURE = """\
generator_args:
  openapi:
    expose:
      classes:
        Animal:
          path: /animal
          parameters: [adopted_by]
        Dog:
          path: /dog
        Person:
          path: /person
    overlay:
      components:
        parameters:
          adopted_by:
            in: query
            name: adopted_by
            schema:
              type: string
            description: The person who adopted the animals
"""


def test_a_python_source_answers_with_a_parameter_the_exposure_adds(tmp_path, sidecar_template):
    host = h.make_host(tmp_path, sidecar_template)
    h.render_linkmo(
        host,
        {
            "data_source": "python",
            "data_object": "pets_source:PetsSource",
            "openapi_file": "docs/openapi.json",
            "entities_file": "web/entities.json",
        },
    )
    project = host / "pets-linkmo"
    assert 'DATA = _setting("DATA", "pets_source:PetsSource")' in (
        project / "src" / "pets_linkmo" / "settings.py"
    ).read_text(encoding="utf-8")
    # The source is a module of the host's own, at the host root.
    shutil.copy2(h.PETS / "pets_source.py", host / "pets_source.py")
    (project / "exposure.yaml").write_text(SOURCE_EXPOSURE, encoding="utf-8")

    def cli(*args: str) -> dict:
        result = h.run_project(project, "-m", "pets_linkmo", *args)
        assert result.returncode == 0, result.stderr
        return json.loads(result.stdout)

    adopted = cli("animal", "--adopted_by", "aoife")
    assert sorted(item["id"] for item in adopted["items"]) == ["biscuit", "mittens"]
    assert h.run_project(project, "-m", "pets_linkmo", "dog", "--adopted_by", "aoife").returncode == 2
    # The identifier alone fetches one record; with an added parameter the source answers a listing.
    assert cli("animal", "rex")["item"]["name"] == "Rex"
    assert cli("animal", "rex", "--adopted_by", "aoife") == {"items": [], "count": 0, "validation_errors": []}
    api = h.run_project(
        project,
        "-c",
        "import json\nfrom fastapi.testclient import TestClient\nfrom pets_linkmo.server import app\n"
        "print(json.dumps(TestClient(app).get('/animal', params={'adopted_by': 'aoife'}).json()))",
    )
    assert api.returncode == 0, api.stderr
    assert json.loads(api.stdout) == adopted
    # A Python source stores a record through its own create, once the project is writable.
    refused = h.run_project(project, "-m", "pets_linkmo", "add", "person", "--id", "finn", "--name", "Finn")
    assert refused.returncode == 2 and "No such command 'add'" in refused.stderr
    stored = subprocess.run(
        [h.PROJECT_PYTHON, "-m", "pets_linkmo", "add", "person", "--id", "finn", "--name", "Finn"],
        cwd=project, env=h.project_env(project) | {"PETS_LINKMO_WRITABLE": "true"}, capture_output=True, text=True,
    )
    assert stored.returncode == 0, stored.stderr
    assert json.loads(stored.stdout) == {"item": {"id": "finn", "name": "Finn"}, "stored": "memory:people"}
    # A hand operation may raise FastAPI's HTTPException, which local mode reports too.
    with open(project / "src" / "pets_linkmo" / "hand.py", "a", encoding="utf-8") as handle:
        handle.write(
            "\n\ndef shelter_of(animal: str) -> dict:\n"
            "    from fastapi import HTTPException\n\n"
            "    raise HTTPException(status_code=404, detail=f'{animal} has no shelter on record')\n"
        )
    exposure = SOURCE_EXPOSURE + SHELTER_OF
    (project / "exposure.yaml").write_text(exposure, encoding="utf-8")
    failed = h.run_project(project, "-m", "pets_linkmo", "shelter-of", "rex")
    assert failed.returncode == 1 and "[404] rex has no shelter on record" in failed.stderr, failed.stderr
    # The browse build passes its parameters with each question to the classes that take them.
    rows = h.run_project(
        project,
        "-c",
        "import json\nfrom pets_linkmo.sources import rows_by_class\n"
        "rows = rows_by_class(params={'adopted_by': 'aoife'})\n"
        "print(json.dumps({name: sorted(r['id'] for r in records) for name, records in rows.items()}))",
    )
    assert rows.returncode == 0, rows.stderr
    assert json.loads(rows.stdout)["Cat"] == ["mittens"]
    # With the files published from the host root where the answers say, the project's own tests pass.
    for recipe in ("gen-openapi", "gen-ui-config"):
        result = h.run_just(project, recipe)
        assert result.returncode == 0, result.stderr
    assert (host / "docs" / "openapi.json").is_file() and (host / "web" / "entities.json").is_file()
    result = h.run_project(project, "-m", "pytest", "-q", "-rs", "-p", "no:cacheprovider")
    assert result.returncode == 0, result.stdout[-3000:]
    assert "just gen-openapi" not in result.stdout and "just gen-ui-config" not in result.stdout, result.stdout
    # Marked as a filter, the added parameter only chooses records, so the answer stays one.
    (project / "exposure.yaml").write_text(
        exposure.replace("            name: adopted_by\n", "            name: adopted_by\n            x-linkmo-filter: true\n"),
        encoding="utf-8",
    )
    assert cli("animal", "biscuit", "--adopted_by", "aoife")["item"]["name"] == "Biscuit"
    assert cli("animal", "rex", "--adopted_by", "aoife") == {"item": None}
    assert cli("animal", "--adopted_by", "aoife") == adopted


SHELTER_OF = """\
      paths:
        /shelter-of:
          get:
            summary: The shelter that houses an animal
            operationId: hand.shelter_of
            parameters:
              - in: query
                name: animal
                schema:
                  type: string
                required: true
                x-linkmo-argument: true
"""


def _run_with_data(project: Path, data_dir: Path, *args: str) -> subprocess.CompletedProcess:
    """Run the pets command line against a data directory other than the host's."""
    env = h.project_env(project) | {"PETS_LINKMO_DATA": str(data_dir)}
    return subprocess.run([h.PROJECT_PYTHON, "-m", "pets_linkmo", *args], cwd=project, env=env, capture_output=True, text=True)


def _listing(project: Path, data_dir: Path, *args: str) -> dict:
    result = _run_with_data(project, data_dir, *args)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def test_records_of_unrelated_classes_may_share_an_identifier(pets_project, tmp_path):
    data = tmp_path / "data"
    data.mkdir()
    (data / "Registry-001.yaml").write_text(
        "animals:\n  - id: galway\n    type: Dog\n    name: Galway the dog\n    species: dog\n"
        "people:\n  - id: galway\n    name: Galway the person\n"
        "shelters:\n  - id: galway\n    name: Galway Paws\n    city: Galway\n",
        encoding="utf-8",
    )
    # The dog again, under its own class, with one more slot: the same record.
    (data / "Dog-001.yaml").write_text("id: galway\nbreed: collie\n", encoding="utf-8")
    person = _listing(project := pets_project, data, "person", "galway")["item"]
    shelter = _listing(project, data, "shelter", "galway")["item"]
    dog = _listing(project, data, "dog", "galway")["item"]
    assert person["name"] == "Galway the person" and "city" not in person
    assert shelter["name"] == "Galway Paws" and shelter["city"] == "Galway"
    assert dog["name"] == "Galway the dog" and dog["breed"] == "collie"
    for scope in ("animal", "person", "shelter"):
        listing = _listing(project, data, scope)
        assert listing["count"] == 1 and listing["validation_errors"] == [], scope


def test_a_data_file_may_hold_a_list_of_root_instances(pets_project, tmp_path):
    data = tmp_path / "data"
    data.mkdir()
    (data / "batch.yaml").write_text(
        "- animals:\n    - id: rex\n      type: Dog\n      name: Rex\n      species: dog\n"
        "  people:\n    - id: aoife\n      name: Aoife\n"
        "- animals:\n    - id: luna\n      type: Dog\n      name: Luna\n      species: dog\n",
        encoding="utf-8",
    )
    animals = _listing(pets_project, data, "animal")
    assert sorted(item["id"] for item in animals["items"]) == ["luna", "rex"]
    assert animals["validation_errors"] == []
    assert _listing(pets_project, data, "person")["count"] == 1


def test_a_designator_naming_an_unknown_class_is_reported_on_the_listing(pets_project, tmp_path):
    data = tmp_path / "data"
    data.mkdir()
    (data / "Animal-001.yaml").write_text("id: nessie\ntype: Monster\nname: Nessie\nspecies: dog\n", encoding="utf-8")
    animals = _listing(pets_project, data, "animal")
    assert animals["count"] == 0
    assert animals["validation_errors"] == ["Animal nessie: type names 'Monster', which the schema does not define"]


@pytest.fixture(scope="module")
def writable_project(tmp_path_factory, sidecar_template) -> Path:
    """A pets project whose owner answered that it stores records and serves the form page."""
    host = h.make_host(tmp_path_factory.mktemp("writable"), sidecar_template)
    h.render_linkmo(host, {"writable": True, "form_page": True})
    project = host / "pets-linkmo"
    (project / "exposure.yaml").write_text(h.PETS_EXPOSURE, encoding="utf-8")
    return project


def _copy_of_the_data(tmp_path: Path) -> Path:
    return Path(shutil.copytree(h.PETS / "data", tmp_path / "data"))


def test_a_writable_project_passes_its_own_tests(writable_project):
    assert 'WRITABLE = _setting("WRITABLE", "true")' in (
        writable_project / "src" / "pets_linkmo" / "settings.py"
    ).read_text(encoding="utf-8")
    result = h.run_project(writable_project, "-m", "pytest", "-q", "-rs", "-p", "no:cacheprovider")
    assert result.returncode == 0, result.stdout[-3000:]
    assert "test_write.py" not in result.stdout, result.stdout


def test_the_command_line_stores_a_validated_record_as_a_file_of_its_own(writable_project, tmp_path):
    data = _copy_of_the_data(tmp_path)

    def add(*args: str) -> subprocess.CompletedProcess:
        return _run_with_data(writable_project, data, "add", *args)

    stored = add("dog", "--id", "fido", "--name", "Fido", "--species", "dog", "--chip", "IE-0009",
                 "--vaccinated", "--favourite_toys", "ball", "--favourite_toys", "rope", "--friends", "rex")
    assert stored.returncode == 0, stored.stderr
    record = {"id": "fido", "name": "Fido", "type": "Dog", "species": "dog", "chip": "IE-0009",
              "vaccinated": True, "favourite_toys": ["ball", "rope"], "friends": ["rex"]}
    assert json.loads(stored.stdout) == {"item": record, "stored": str(data / "Dog-fido.yaml")}
    written = (data / "Dog-fido.yaml").read_text(encoding="utf-8")
    assert h.yaml.safe_load(written) == record and "favourite_toys:\n  - ball\n  - rope\n" in written
    # The next process reads the file back as a Dog, among the animals.
    assert _listing(writable_project, data, "dog", "fido") == {"item": record}
    assert _listing(writable_project, data, "animal")["count"] == 16
    # An identifier is taken once, whichever file holds its record.
    for taken in ("fido", "rex"):
        again = add("dog", "--id", taken, "--name", "Again", "--species", "dog")
        assert again.returncode == 1 and f"[409] Dog {taken} exists already" in again.stderr
    assert add("animal", "--id", "rex", "--name", "Again", "--species", "rabbit").returncode == 1
    # The datamodel refuses a record, and so does a reference that names no record.
    missing = add("dog", "--name", "Pup")
    assert missing.returncode == 1 and "[422] id: Field required" in missing.stderr
    bad = add("dog", "--id", "pup", "--species", "dragon")
    assert bad.returncode == 2 and "'dragon' is not one of" in bad.stderr
    lost = add("dog", "--id", "pup", "--species", "dog", "--friends", "nobody")
    assert lost.returncode == 1 and "[422] friends: no Animal has the id 'nobody'" in lost.stderr
    assert sorted(p.name for p in data.glob("Dog-*")) == ["Dog-fido.yaml"]


def test_a_record_file_names_its_class_and_never_replaces_another(writable_project, tmp_path):
    data = _copy_of_the_data(tmp_path)
    source = tmp_path / "tom.yaml"
    source.write_text("id: tom\ntype: Cat\nname: Tom\nspecies: cat\nindoor: true\narrived_on: 2026-12-03\n", encoding="utf-8")
    # The designator names a class below the command's, so the record is stored as a Cat.
    stored = _run_with_data(writable_project, data, "add", "animal", "--from-file", str(source), "--name", "Tom the cat")
    assert stored.returncode == 0, stored.stderr
    assert json.loads(stored.stdout)["stored"] == str(data / "Cat-tom.yaml")
    cat = _listing(writable_project, data, "cat", "tom")["item"]
    assert cat["name"] == "Tom the cat" and cat["indoor"] is True and cat["arrived_on"] == "2026-12-03"
    wrong = tmp_path / "wrong.yaml"
    wrong.write_text("id: sam\ntype: Person\nname: Sam\nspecies: cat\n", encoding="utf-8")
    refused = _run_with_data(writable_project, data, "add", "animal", "--from-file", str(wrong))
    assert refused.returncode == 1 and "[422] type: 'Person' is not Animal or a class below it" in refused.stderr
    # Two identifiers that make one file name get two files.
    for identifier in ("a:b", "a_b"):
        result = _run_with_data(writable_project, data, "add", "shelter", "--id", identifier, "--name", identifier)
        assert result.returncode == 0, result.stderr
    assert sorted(p.name for p in data.glob("Shelter-a*")) == ["Shelter-a_b-2.yaml", "Shelter-a_b.yaml"]
    assert _listing(writable_project, data, "shelter")["count"] == 6


def test_the_api_stores_a_record_for_a_caller_with_the_key(writable_project, tmp_path):
    data = tmp_path / "not-yet"
    script = textwrap.dedent(
        """
        import json
        from fastapi.testclient import TestClient
        from pets_linkmo.server import app

        record = {"id": "galway-paws", "name": "Galway Paws", "city": "Galway"}
        with TestClient(app) as client:
            contract = client.get("/openapi.json").json()
            answers = [
                client.post("/shelter", json=record),
                client.post("/shelter", json=record, headers={"X-API-Key": "wrong"}),
                client.post("/shelter", json=record, headers={"X-API-Key": "s3cret"}),
                client.post("/shelter", json=record, headers={"X-API-Key": "s3cret"}),
                client.post("/shelter", json=record | {"id": "other", "town": "Galway"}, headers={"X-API-Key": "s3cret"}),
                client.get("/shelter", params={"id": "galway-paws"}),
                client.post("/registry", json={}, headers={"X-API-Key": "s3cret"}),
            ]
        print(json.dumps({
            "answers": [[a.status_code, a.json()] for a in answers],
            "post": contract["paths"]["/shelter"]["post"],
            "registry": sorted(contract["paths"]["/registry"]),
            "schemes": contract["components"]["securitySchemes"],
        }))
        """
    )
    exposure = tmp_path / "exposure.yaml"
    exposure.write_text(h.PETS_EXPOSURE.replace("        Shelter:\n", "        Registry:\n          path: /registry\n        Shelter:\n"), encoding="utf-8")
    env = h.project_env(writable_project) | {
        "PETS_LINKMO_DATA": str(data),
        "PETS_LINKMO_API_KEY": "s3cret",
        "PETS_LINKMO_EXPOSURE": str(exposure),
    }
    result = subprocess.run([h.PROJECT_PYTHON, "-c", script], cwd=writable_project, env=env, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    seen = json.loads(result.stdout)
    record = {"id": "galway-paws", "name": "Galway Paws", "city": "Galway"}
    statuses = [status for status, _ in seen["answers"]]
    assert statuses == [401, 401, 201, 409, 422, 200, 405], seen["answers"]
    assert seen["answers"][2][1] == {"item": record, "stored": str(data / "Shelter-galway-paws.yaml")}
    assert "town: Extra inputs are not permitted" in seen["answers"][4][1]["detail"]
    assert seen["answers"][5][1] == {"item": record}
    # The first record makes the data directory.
    assert [p.name for p in data.iterdir()] == ["Shelter-galway-paws.yaml"]
    # The contract shows the POST, its body, and the key it needs. Registry has no identifier, so no POST.
    assert seen["post"]["requestBody"]["content"]["application/json"]["schema"] == {"$ref": "#/components/schemas/Shelter"}
    assert seen["post"]["security"] == [{"WriteKey": []}]
    assert seen["schemes"] == {"WriteKey": {"type": "apiKey", "in": "header", "name": "X-API-Key"}}
    assert seen["registry"] == ["get"]


def test_a_project_stores_nothing_until_its_owner_says_so(pets_project):
    refused = h.run_project(pets_project, "-m", "pets_linkmo", "add", "dog", "--id", "fido")
    assert refused.returncode == 2 and "No such command 'add'" in refused.stderr
    api = h.run_project(
        pets_project,
        "-c",
        "from fastapi.testclient import TestClient\nfrom pets_linkmo.server import app\n"
        "print(TestClient(app).post('/dog', json={'id': 'fido'}).status_code)",
    )
    assert api.returncode == 0 and api.stdout.strip() == "405", api.stderr


def test_a_form_offers_the_slots_of_its_class_and_the_records_a_reference_may_name(writable_project):
    script = textwrap.dedent(
        """
        import json
        import jsonschema
        from fastapi.testclient import TestClient
        from pets_linkmo.server import app

        with TestClient(app) as client:
            form = client.get("/forms/dog.json").json()
            # Every dog in the data satisfies the form, once the designator the form leaves out is gone.
            for dog in client.get("/dog").json()["items"]:
                jsonschema.validate({k: v for k, v in dog.items() if k != "type"}, form)
            page = client.get("/forms")
            print(json.dumps({
                "index": [entry["key"] for entry in client.get("/forms/index.json").json()],
                "form": form,
                "page": [page.status_code, "json-editor@" in page.text, "connect-src 'self'" in page.headers["content-security-policy"]],
            }))
        """
    )
    result = h.run_project(writable_project, "-c", script)
    assert result.returncode == 0, result.stderr
    seen = json.loads(result.stdout)
    assert seen["index"] == ["animal", "dog", "cat", "person", "shelter"]
    form = seen["form"]
    # The slots of the topmost class come first, the identifier before them, and the designator is left out.
    assert list(form["properties"])[:5] == ["id", "name", "description", "species", "status"]
    assert "type" not in form["properties"] and form["required"] == ["id"] and form["additionalProperties"] is False
    assert form["properties"]["species"]["enum"] == ["dog", "cat", "rabbit", "guinea_pig"]
    assert form["properties"]["age_in_years"]["type"] == "integer" and form["properties"]["vaccinated"]["type"] == "boolean"
    arrived_on = {k: v for k, v in form["properties"]["arrived_on"].items() if k != "propertyOrder"}
    assert arrived_on == {"type": "string", "format": "date", "title": "arrived on", "description": "The day the animal arrived."}
    friends = form["properties"]["friends"]
    assert friends["type"] == "array" and friends["uniqueItems"] is True
    assert len(friends["items"]["enum"]) == 15 and "whiskers" in friends["items"]["enum"]
    assert seen["page"] == [200, True, True]


def test_the_form_page_is_an_answer_of_its_own(writable_project, pets_project):
    script = (
        "from fastapi.testclient import TestClient\nfrom pets_linkmo.server import app\n"
        "client = TestClient(app)\nprint(client.get('/forms/index.json').status_code, client.get('/forms').status_code)"
    )
    # A project that stores no records has neither the forms nor the page.
    plain = h.run_project(pets_project, "-c", script)
    assert plain.returncode == 0 and plain.stdout.split() == ["404", "404"], plain.stderr
    # A writable project has the forms, and the page only when it asks for it.
    env = h.project_env(writable_project) | {"PETS_LINKMO_FORM_PAGE": "false"}
    forms_only = subprocess.run([h.PROJECT_PYTHON, "-c", script], cwd=writable_project, env=env, capture_output=True, text=True)
    assert forms_only.returncode == 0 and forms_only.stdout.split() == ["200", "404"], forms_only.stderr


def test_fetch_assets_keeps_only_pinned_files_and_reads_the_registry_npm_uses(writable_project, tmp_path):
    package = tmp_path / "json-editor.tgz"
    with tarfile.open(package, "w:gz") as archive:
        for name, content in (
            ("package/package.json", b'{"name": "@json-editor/json-editor", "version": "2.17.4"}'),
            ("package/dist/jsoneditor.js", b"// not json-editor"),
        ):
            member = tarfile.TarInfo(name)
            member.size = len(content)
            archive.addfile(member, io.BytesIO(content))
    # Every other package comes from a registry that answers nothing.
    refused = h.run_just(writable_project, "fetch-assets", str(package), "http://127.0.0.1:9/")
    assert refused.returncode != 0 and "@json-editor/json-editor 2.17.4: its dist/jsoneditor.js is not the pinned file" in refused.stderr
    assert "redoc 2.5.4:" in refused.stderr and not (writable_project / "vendor").exists()
    # With no npm_config_registry, the registry line of ~/.npmrc names the registry.
    (tmp_path / ".npmrc").write_text("registry=https://npm.example/repository/npm/\n", encoding="utf-8")
    env = {k: v for k, v in h.project_env(writable_project).items() if k.lower() != "npm_config_registry"}
    script = "from pets_linkmo.web_assets import package_url, registry\nprint(package_url(registry(), '@scalar/api-reference', '1.0.0'))"
    found = subprocess.run(
        [h.PROJECT_PYTHON, "-c", script], cwd=writable_project, env=env | {"HOME": str(tmp_path)}, capture_output=True, text=True
    )
    assert found.stdout.strip() == "https://npm.example/repository/npm/@scalar/api-reference/-/api-reference-1.0.0.tgz", found.stderr


def test_fetch_assets_copies_the_pinned_releases_from_a_registry(writable_project):
    try:
        result = h.run_just(writable_project, "fetch-assets", "https://registry.npmjs.org/", timeout=900)
        assert result.returncode == 0, result.stderr
        assert sorted(p.name for p in (writable_project / "vendor").iterdir()) == [
            "jsoneditor.js", "redoc.standalone.js", "scalar.js", "swagger-ui-bundle.js", "swagger-ui.css"
        ]
    finally:
        shutil.rmtree(writable_project / "vendor", ignore_errors=True)
