# Where the package boundaries came from

The starting inventory contained 115 frameworks and 107 libraries. The 50 Flightdeck entries cover tensor operations. This collection focuses on application-level event ordering and on algorithms needed before or after those operations. The selection is an engineering judgment based on documented behaviors. The research did not measure market demand or benchmark Python.

| Documented problem | Blyx design decision |
|---|---|
| Content passes through multiple editorial stages. [Wagtail features](https://wagtail.org/features/) | Edition Review ties sign-off to a revision. Embargo Clock models release time independently of approval. |
| A worker can receive a message more than once. [Celery tasks](https://docs.celeryq.dev/en/stable/userguide/tasks.html) | Outbox Delivery emits commands for a stable item ID. The caller persists the state and deduplicates actual sends. |
| A nested transaction has a different lifecycle from its parent. [SQLAlchemy transactions](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html) | Savepoint Batch counts outstanding scopes and rejects a premature outer commit. |
| Decimal amounts require a deliberate rounding policy. [Python decimal](https://docs.python.org/3/library/decimal.html) | Installment Piece works in integer minor units and distributes the remainder by installment position. |
| Grouped samples need different validation splits from independent rows. [scikit-learn cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) | Heldout Group identifies groups in encounter order. Fold Holdout fences callbacks by fold ID. |
| A coordinate operation depends on the coordinate reference system. [GeoPandas projections](https://geopandas.org/en/stable/docs/user_guide/projections.html) | CRS Handoff issues a transform request and requires a matching completion before merge. Coordinate transformation belongs in the caller’s geospatial adapter. |
| Audio frames have sampling and encoding boundaries. [Python wave](https://docs.python.org/3/library/wave.html) | Take Punch uses sample positions. PCM Sign Extend interprets 16-bit samples. Audio Preroll counts frames before playback. |
| Filtering requires a policy at image boundaries. [OpenCV filtering](https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html) | FIR Point explicitly uses zero padding before the first sample. Median Three handles isolated impulses in a three-sample window. |
| A repeated test may yield inconsistent results. [pytest flaky tests](https://docs.pytest.org/en/stable/explanation/flaky.html) | Test Flips distinguishes alternating outcomes from a long consecutive failure streak. Neither statistic identifies the underlying cause. |
| Sorted insertion points and fixed-grid integration have precise boundary rules. [Python bisect](https://docs.python.org/3/library/bisect.html) · [SciPy Simpson integration](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.simpson.html) | Lower Bound Pos selects the left edge of ties. Simpson Uniform accepts an odd sample count on an equally spaced grid. |

## Release evidence

Each framework has a hand-authored event history with expected commands, tests of saved quantities and next states, and a runnable command-line entry point. A rejected single event preserves state. Batch replay stops on rejection. Restoring a snapshot uses the public three-number representation documented in each guide. Hosts must preserve snapshot provenance.

Each library has example and boundary fixtures. An additional 704 seeded comparisons for 22 libraries were constructed using Python standard-library APIs or separate reference implementations. All resulting fixtures are stored as Blyx checks. Passing these cases establishes behavior on the tested inputs. Hardware acceleration, runtime speedups and external service interoperability were outside this release’s measurements.
