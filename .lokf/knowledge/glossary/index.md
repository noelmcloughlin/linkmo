# Glossary

* [Exposure file](exposure-file.md) - The YAML file in a linkmo project, exposure.yaml by default, that names which schema classes the command line and the API expose, under which paths, which parameters they add, and which hand-written operations exist beside them.
* [Hand-written operation](hand-written-operation.md) - A function in a linkmo project's hand.py that the exposure file's overlay binds to a path, which the API serves and the command line offers as a command; the template creates hand.py once, starting with summary.
* [Count table](count-table.md) - tests/expected_counts.yaml in a linkmo project: the questions the project's data must answer and how many records each returns, checked through both the command line and the API by the project's own tests.
* [Data source](data-source.md) - Where a linkmo project's records come from, as the data_source answer chooses: a directory of YAML instance files read through the datamodel, or a Python object with query(class_name, **filters); how files map to classes and how records that share an identifier merge.
