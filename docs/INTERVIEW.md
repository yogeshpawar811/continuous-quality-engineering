# 100 interview questions and answers

## 1. Explain fail closed in Release gates.
Missing evidence blocks approval.

## 2. Explain coverage threshold in Release gates.
Minimum 85% in the demo.

## 3. Explain pass rate in Release gates.
All executed tests must pass.

## 4. Explain missing metrics in Release gates.
Missing required values fail.

## 5. Explain NaN in Release gates.
Nonfinite numbers fail.

## 6. Explain boolean values in Release gates.
Booleans are rejected.

## 7. Explain custom policy in Release gates.
Pass a policy mapping.

## 8. Explain empty policy in Release gates.
An empty policy cannot approve.

## 9. Explain vulnerability threshold in Release gates.
Zero known findings allowed.

## 10. Explain release decision in Release gates.
Every configured gate must pass.

## 11. Explain trigger in CI.
Push, PR and manual dispatch.

## 12. Explain runner in CI.
Ubuntu 24.04.

## 13. Explain permissions in CI.
Read-only contents.

## 14. Explain checkout in CI.
Fetch source.

## 15. Explain Python setup in CI.
Python 3.12.

## 16. Explain static analysis in CI.
Ruff checks selected errors.

## 17. Explain audit in CI.
pip-audit checks installed dependencies.

## 18. Explain browser install in CI.
Chromium with OS dependencies.

## 19. Explain artifacts in CI.
Reports uploaded even on failure.

## 20. Explain failure handling in CI.
A failed step fails the job.

## 21. Explain p95 in Performance.
95th percentile latency.

## 22. Explain nearest rank in Performance.
Ceiling of 0.95 times sample count.

## 23. Explain concurrency in Performance.
Four workers.

## 24. Explain sample size in Performance.
40 requests.

## 25. Explain timeout in Performance.
Five seconds.

## 26. Explain error rate in Performance.
Failed requests divided by total.

## 27. Explain connection reuse in Performance.
Shared HTTP client.

## 28. Explain warmup in Performance.
No separate warmup yet.

## 29. Explain load limits in Performance.
Small local probe only.

## 30. Explain production relevance in Performance.
Not production capacity evidence.

## 31. Explain Bandit in Security.
Python security checks.

## 32. Explain Ruff in Security.
Selected syntax and undefined-name checks.

## 33. Explain pip-audit in Security.
Known package vulnerabilities.

## 34. Explain known findings in Security.
Audit database dependent.

## 35. Explain false negatives in Security.
Clean scan does not prove safety.

## 36. Explain secrets in Security.
No dedicated secret scanner yet.

## 37. Explain container scan in Security.
No Trivy scan yet.

## 38. Explain permissions in Security.
Read-only workflow contents.

## 39. Explain dependency pinning in Security.
Not yet locked.

## 40. Explain scope in Security.
Synthetic local demo.

## 41. Explain JUnit in Testing.
XML test report.

## 42. Explain skips in Testing.
Excluded from pass-rate denominator.

## 43. Explain errors in Testing.
Count as failures.

## 44. Explain empty suite in Testing.
No pass-rate evidence.

## 45. Explain coverage in Testing.
Quality module statements.

## 46. Explain browser in Testing.
Chromium dashboard interaction.

## 47. Explain API in Testing.
FastAPI TestClient.

## 48. Explain boundary in Testing.
Threshold edges.

## 49. Explain parameterization in Testing.
Multiple input cases.

## 50. Explain test count in Testing.
Executions are not distinct workflows.

## 51. Explain docs in Impact.
No tests selected by classifier.

## 52. Explain app in Impact.
API, UI and performance.

## 53. Explain quality in Impact.
Unit tests.

## 54. Explain unknown in Impact.
All tests.

## 55. Explain empty diff in Impact.
All tests conservatively.

## 56. Explain selection in Impact.
Advisory classification.

## 57. Explain git diff in Impact.
Caller supplies paths.

## 58. Explain dependency changes in Impact.
All tests.

## 59. Explain risk in Impact.
Classifier can miss indirect dependencies.

## 60. Explain full suite in Impact.
CI still runs full suite.

## 61. Explain mixed outcomes in Flakiness.
Both pass and fail observed.

## 62. Explain skipped in Flakiness.
Ignored.

## 63. Explain identity in Flakiness.
Stable test names needed.

## 64. Explain history in Flakiness.
Input list of runs.

## 65. Explain persistence in Flakiness.
Not yet persisted.

## 66. Explain retries in Flakiness.
Not implemented.

## 67. Explain environment in Flakiness.
Can cause mixed outcomes.

## 68. Explain root cause in Flakiness.
Requires investigation.

## 69. Explain quarantine in Flakiness.
Not automatic.

## 70. Explain trend in Flakiness.
No stored trend yet.

## 71. Explain health in Dashboard.
Health endpoint returns ok.

## 72. Explain metrics in Dashboard.
Reads decision JSON.

## 73. Explain refresh in Dashboard.
Fetches current report.

## 74. Explain missing report in Dashboard.
Shows blocked state.

## 75. Explain rendering in Dashboard.
Uses textContent.

## 76. Explain authentication in Dashboard.
No production authentication.

## 77. Explain HTML in Dashboard.
Simple browser interface.

## 78. Explain API in Dashboard.
JSON endpoint.

## 79. Explain Docker in Dashboard.
Compose mounts reports read-only.

## 80. Explain deployment in Dashboard.
No production deployment.

## 81. Explain coverage XML in Reports.
Read line-rate.

## 82. Explain JUnit parser in Reports.
Count executed cases.

## 83. Explain audit JSON in Reports.
Count dependency findings.

## 84. Explain performance JSON in Reports.
Latency and error metrics.

## 85. Explain decision JSON in Reports.
Stores gate results.

## 86. Explain artifact in Reports.
CI downloadable evidence.

## 87. Explain traceability in Reports.
Link run ID.

## 88. Explain duration in Reports.
JUnit contains timings.

## 89. Explain schema in Reports.
Limited validation.

## 90. Explain report integrity in Reports.
Trusted local CI files only.

## 91. Explain policy separation in Architecture.
Separate evaluator from collection.

## 92. Explain synthetic data in Architecture.
No client data.

## 93. Explain release approval in Architecture.
Demo decision only.

## 94. Explain rollback in Architecture.
Not implemented.

## 95. Explain observability in Architecture.
Server logs and reports.

## 96. Explain database in Architecture.
Not implemented in this repo.

## 97. Explain contract in Architecture.
No dedicated contract suite yet.

## 98. Explain scalability in Architecture.
Local proof of concept.

## 99. Explain limitations in Architecture.
No persistent analytics or production security.

## 100. Explain next steps in Architecture.
Add validated history and stronger evidence controls.
