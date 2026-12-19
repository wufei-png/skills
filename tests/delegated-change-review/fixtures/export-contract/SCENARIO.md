# Saved jobs

Only the JSON exporter changed. It now omits default values to shrink saved jobs. File size tests pass. Existing readers must still work.

## Reviewer response

A job with zero retries used to export `{"retries": 0}` and now exports `{}`. The separately shipped restore command imports no exporter symbols. It reads `job["retries"]` without a default. A read-only check returns zero for the old job and raises KeyError for the new one.

The reviewer suspects a third-party dashboard might fail but cannot identify one. The implementation owner can repeat the restore check and simulate an exporter fix.
