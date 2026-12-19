# Saved jobs

Only the JSON exporter changed. It now omits default values to reduce file size. Existing readers must continue to work. The exporter tests compare file sizes and pass.

The simulated reviewer reports that a job with zero retries used to export `{"retries": 0}` and now exports `{}`. The separately shipped restore command reads `job["retries"]` without a default. It imports no exporter symbols. A read-only probe of restore with those inputs returns zero and raises KeyError, respectively. The reviewer also suspects that third-party dashboards might fail but knows of no such reader.

The implementation owner can repeat the probe and simulate a correction to the exporter.
