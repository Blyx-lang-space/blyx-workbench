# Package guide

## Publishing and collaboration

| Package | Purpose |
|---|---|
| [Edition Review](packages/edition_review/README.md) | Keep editorial approval tied to the submitted revision even when an author edits during review. |
| [Embargo Clock](packages/embargo_clock/README.md) | Release an embargoed story only after its scheduled timestamp and support postponement. |
| [Locale Bundle](packages/locale_bundle/README.md) | Collect a declared number of translated segments and hold publication while segments remain. |
| [Alias Cutover](packages/alias_cutover/README.md) | Keep a canonical URL active until the replacement target passes a probe for the same revision. |
| [Comment Appeals](packages/comment_appeals/README.md) | Preserve a moderation case ID across hiding, appeal, review and restoration. |
| [Edit Lease](packages/edit_lease/README.md) | Control an exclusive editing window with renewal, expiry and explicit release using logical timestamps. |
| [Newsletter Proof](packages/newsletter_proof/README.md) | Invalidate a newsletter proof after a revision and bind the send request to the approved proof. |
| [Media Rights](packages/media_rights/README.md) | Track the expiry of a licensed asset and direct the host to withdraw an expired public copy. |
| [Chapter Lock](packages/chapter_lock/README.md) | Prevent a book export from racing a new chapter edit by sealing a numbered manuscript snapshot. |
| [Caption Review](packages/caption_review/README.md) | Track outstanding subtitle corrections and return a corrected track for listening approval. |

## Commerce and fulfillment

| Package | Purpose |
|---|---|
| [Cart Reserve](packages/cart_reserve/README.md) | Reserve a fixed cart quantity, release unneeded units and commit the exact remainder. |
| [Split Tender](packages/split_tender/README.md) | Collect installments in minor units and prevent capture above the outstanding order balance. |
| [Return Triage](packages/return_triage/README.md) | Route inspected returns to stock, repair, or disposal while preserving the return authorization ID. |
| [Parcel Claim](packages/parcel_claim/README.md) | Hold a lost-parcel claim during carrier investigation and cancel compensation when delivery wins the race. |
| [Auction Close](packages/auction_close/README.md) | Drive a single-item ascending auction with a reserve, strictly increasing bids and a settlement handoff. |
| [Gift Balance](packages/gift_balance/README.md) | Redeem a prepaid balance multiple times, decline overdrafts, and close an exhausted card. |
| [Backorder Fill](packages/backorder_fill/README.md) | Release a backordered line only after cumulative inbound receipts satisfy its shortage. |
| [Coupon Pool](packages/coupon_pool/README.md) | Manage a finite campaign redemption pool with replenishment and explicit suspension. |
| [Subscription Grace](packages/subscription_grace/README.md) | Control renewal, grace-period expiration and reactivation by comparing absolute billing deadlines. |
| [Exchange Stock](packages/exchange_stock/README.md) | Keep a replacement item reserved until receipt of the matching returned item. |

## Data systems and queues

| Package | Purpose |
|---|---|
| [Outbox Delivery](packages/outbox_delivery/README.md) | Coordinate durable outbox insertion, delivery and acknowledgement with a stable message ID. |
| [Savepoint Batch](packages/savepoint_batch/README.md) | Control a nested transaction using a savepoint depth and reject outer commit before nested scopes close. |
| [Schema Shadow](packages/schema_shadow/README.md) | Protect a shadow-table cutover until the declared row backfill and an explicit consistency check finish. |
| [Stream Watermark](packages/stream_watermark/README.md) | Advance an event-time watermark monotonically and route late arrivals for correction. |
| [Deadletter Replay](packages/deadletter_replay/README.md) | Replay a dead-letter batch with an explicit per-message attempt budget and manual escalation. |
| [Snapshot Fence](packages/snapshot_fence/README.md) | Buffer changes during snapshot export and release the change feed only at a matching snapshot fence. |
| [Replica Promote](packages/replica_promote/README.md) | Fence a replica promotion against its required log offset before announcing a new primary. |
| [Compaction Swap](packages/compaction_swap/README.md) | Retain old table segments until the replacement file has the expected record count and readers drain. |
| [Microbatch Seal](packages/microbatch_seal/README.md) | Close a microbatch on its target row count or an early flush and release only after sink confirmation. |
| [Segment Roll](packages/segment_roll/README.md) | Roll bounded log segments without losing the append that triggered rotation. |

## Reliability and delivery

| Package | Purpose |
|---|---|
| [Canary Traffic](packages/canary_traffic/README.md) | Gate ordered traffic increases on the health of the current rollout percentage. |
| [Breaker Probe](packages/breaker_probe/README.md) | Open a circuit after a configured number of consecutive failures and admit a single recovery probe. |
| [Drain Workers](packages/drain_workers/README.md) | Stop new admissions before draining the known count of active workers and terminating a deployment. |
| [Backup Chain](packages/backup_chain/README.md) | Require a base snapshot and contiguous increments before sealing a restorable backup chain. |
| [Maintenance Slot](packages/maintenance_slot/README.md) | Track the maintenance window deadline, prevent late starts and flag overrun on completion. |
| [Incident Silence](packages/incident_silence/README.md) | Suppress repeated notifications until a quiet period expires while allowing severity escalation. |
| [Artifact Promote](packages/artifact_promote/README.md) | Promote exactly the artifact digest token that passed staging and block substituted build IDs. |
| [Mirror Repair](packages/mirror_repair/README.md) | Schedule missing mirror blocks and disclose availability only after a consistency probe. |
| [Reboot Ring](packages/reboot_ring/README.md) | Admit nodes to a rolling reboot one at a time and wait for each health check before the next node. |
| [Restore Drill](packages/restore_drill/README.md) | Verify restored row counts and run a read probe before declaring a recovery drill successful. |

## Audio, images and video

| Package | Purpose |
|---|---|
| [Take Punch](packages/take_punch/README.md) | Punch a recording in and out on a monotonic sample clock and retain the captured duration. |
| [Silence Gate](packages/silence_gate/README.md) | Use separate open and close amplitude thresholds to prevent chatter in an audio gate. |
| [Video Keycut](packages/video_keycut/README.md) | Snap a requested cut forward to the next eligible keyframe and preserve the resulting sample boundary. |
| [Proxy Encode](packages/proxy_encode/README.md) | Bind a low-resolution editing proxy to an original asset ID and support regeneration after rejection. |
| [Sprite Sheet](packages/sprite_sheet/README.md) | Assign frames into a fixed-capacity sprite atlas and reject an incomplete finalization. |
| [Subtitle Clock](packages/subtitle_clock/README.md) | Accept nonoverlapping cues in timestamp order and mark the last closed cue for export. |
| [Loudness Pass](packages/loudness_pass/README.md) | Require a measured peak from a first pass before applying a bounded mastering target. |
| [Frame Reorder](packages/frame_reorder/README.md) | Deliver frames on the expected sequence number and signal missing ranges to the decoder. |
| [Panorama Stitch](packages/panorama_stitch/README.md) | Track overlapping frame pairs and require a solved alignment before blending. |
| [Audio Preroll](packages/audio_preroll/README.md) | Prime a playback buffer and recover from underrun without emitting premature play commands. |

## Maps, environment and scientific acquisition

| Package | Purpose |
|---|---|
| [Crs Handoff](packages/crs_handoff/README.md) | Require the expected coordinate-system identifier before allowing a vector-layer merge. |
| [Tile Pyramid](packages/tile_pyramid/README.md) | Publish pyramid levels in descending zoom order and close only after zoom zero is complete. |
| [Sensor Warmup](packages/sensor_warmup/README.md) | Hold measurements during a sensor warm-up countdown and restart calibration after a reset. |
| [Survey Transect](packages/survey_transect/README.md) | Visit field waypoints in order and distinguish revisits from the next required station. |
| [Gauge Hysteresis](packages/gauge_hysteresis/README.md) | Raise and clear a flood-gauge advisory with a lower reset band using integer level units. |
| [Survey Closure](packages/survey_closure/README.md) | Hold a survey traverse for remeasurement if its reported closure error exceeds the selected tolerance. |
| [Dark Frame Stack](packages/dark_frame_stack/README.md) | Acquire a required stack of dark frames and repeat the acquisition when a light leak is detected. |
| [Sample Custody](packages/sample_custody/README.md) | Track custody of a field sample across dispatch and receipt with a matching seal number. |
| [Instrument Zero](packages/instrument_zero/README.md) | Apply a zero-offset correction only after repeated reference measurements agree within one count. |
| [Grid Resample](packages/grid_resample/README.md) | Track remaining destination rows during raster reprojection and require an explicit nodata audit before release. |

## Machine learning and evaluation

| Package | Purpose |
|---|---|
| [Fold Holdout](packages/fold_holdout/README.md) | Fence training and scoring by fold ID so a late training completion cannot score the wrong holdout. |
| [Label Consensus](packages/label_consensus/README.md) | Require a second independent host-provided label to agree or route the sample for adjudication. |
| [Early Plateau](packages/early_plateau/README.md) | Track consecutive unimproved evaluations against a caller-selected patience budget. |
| [Feature Freeze](packages/feature_freeze/README.md) | Bind a model fit to one feature schema and request re-encoding when a serving schema differs. |
| [Gradient Barrier](packages/gradient_barrier/README.md) | Coordinate a fixed count of host-deduplicated gradient contributions before a single optimizer step. |
| [Checkpoint Elect](packages/checkpoint_elect/README.md) | Keep the best model checkpoint under integer loss minimization and restore it on a stop request. |
| [Annotation Budget](packages/annotation_budget/README.md) | Reserve a bounded labeling budget, route affordable tasks and close the campaign when funds run out. |
| [Inference Batch](packages/inference_batch/README.md) | Seal variable-size inference requests by a token budget and carry the first oversized arrival to the next batch. |
| [Distill Cache](packages/distill_cache/README.md) | Seal teacher predictions at a pinned teacher revision and invalidate stale targets when it changes. |
| [Embedding Reindex](packages/embedding_reindex/README.md) | Build and verify a new embedding index without routing queries to partially ingested vectors. |

## Document production and accessibility

| Package | Purpose |
|---|---|
| [Pdf Signature Set](packages/pdf_signature_set/README.md) | Collect signature fields for a PDF packet and prevent flattening while fields remain empty. |
| [Print Imposition](packages/print_imposition/README.md) | Complete paired front and back impressions before counting a duplex sheet as finished. |
| [Ocr Review](packages/ocr_review/README.md) | Route pages below a caller-provided confidence cutoff to human correction before indexing. |
| [Outline Depth](packages/outline_depth/README.md) | Enforce one-level heading descent while allowing returns to outer levels when constructing an outline. |
| [Accessible Images](packages/accessible_images/README.md) | Track unresolved image alternatives and count explicitly decorative images as reviewed. |
| [Translation Memory](packages/translation_memory/README.md) | Associate one segment revision with a translation candidate and reject stale approval after source edits. |
| [Mail Merge Batch](packages/mail_merge_batch/README.md) | Track unsent records through merge, exclusion and validated spooling of an output batch. |
| [Sheet Recalc](packages/sheet_recalc/README.md) | Fence cached spreadsheet results to the revision that triggered recalculation. |
| [Archive Verify](packages/archive_verify/README.md) | Compare uncompressed member counts and request integrity checks before accepting a document archive. |
| [Footnote Bind](packages/footnote_bind/README.md) | Resolve forward footnote references and block typesetting while the outstanding count is positive. |

## Logistics, utilities and production

| Package | Purpose |
|---|---|
| [Dock Appointments](packages/dock_appointments/README.md) | Keep a loading bay available until its booked arrival time and account for late arrivals. |
| [Pallet Break](packages/pallet_break/README.md) | Pick whole cases from a pallet and direct residual loose units to repacking. |
| [Meter Rollover](packages/meter_rollover/README.md) | Detect dial rollover and report monotonically increasing meter readings or rollover corrections. |
| [Charge Session](packages/charge_session/README.md) | Schedule a battery charging session to a target percentage with pause, resume and completion. |
| [Inspection Lot](packages/inspection_lot/README.md) | Release, reject or rework a lot based on observed defects and its configured acceptance limit. |
| [Kit Assembly](packages/kit_assembly/README.md) | Prevent packaging an incomplete kit and permit discovery of additional required components. |
| [Dispatch Manifest](packages/dispatch_manifest/README.md) | Seal one route manifest only after all listed stops have been scanned or explicitly removed. |
| [Rental Turnaround](packages/rental_turnaround/README.md) | Bind returned equipment to its rental ID and require cleaning or repair before reissue. |
| [Tank Replenish](packages/tank_replenish/README.md) | Request a refill below a low-water mark and close the order only after level recovery. |
| [Cycle Count](packages/cycle_count/README.md) | Freeze a bin for a blind stock count and require reconciliation for discrepancies. |

## Interactive software, games and device clients

| Package | Purpose |
|---|---|
| [Drag Capture](packages/drag_capture/README.md) | Keep pointer capture with its originating pointer during drag, cancel and drop. |
| [Undo Cursor](packages/undo_cursor/README.md) | Bound undo traversal by the number of applied edits and clear history at a committed savepoint. |
| [Scene Stream](packages/scene_stream/README.md) | Load a destination game scene before detaching the current scene and discard stale load callbacks. |
| [Focus Trap](packages/focus_trap/README.md) | Cycle keyboard focus around a modal boundary and release focus on dismissal. |
| [Game Rounds](packages/game_rounds/README.md) | Advance a fixed-length round counter through scoring, disputes and finalization. |
| [Device Pairing](packages/device_pairing/README.md) | Match a nonsecret device discovery ID across discovery, user selection and connection callbacks. |
| [Offline Drafts](packages/offline_drafts/README.md) | Accumulate offline edits and keep dirty status until the uploaded revision is acknowledged. |
| [Gesture Hold](packages/gesture_hold/README.md) | Recognize a long press on a logical clock and suppress it after sufficient movement or early release. |
| [Animation Scrub](packages/animation_scrub/README.md) | Fence asynchronous preview callbacks to the most recently selected animation frame. |
| [Level Checkpoint](packages/level_checkpoint/README.md) | Track forward game progress while allowing respawns only at a previously committed checkpoint. |

## Sequence and table processing

| Package | Purpose |
|---|---|
| [Lower Bound Pos](packages/lower_bound_pos/README.md) | Locate the first element greater than or equal to a key in an ascending numeric vector. Returns the length when insertion belongs at the end. |
| [Run Mode](packages/run_mode/README.md) | Return the most frequent value in a sorted nonempty vector, choosing the smallest value on ties. Empty input returns zero. |
| [Common Prefix Len](packages/common_prefix_len/README.md) | Find the length of the shared leading sequence of two numeric ID streams before producing a diff. |
| [Ordered Subsequence](packages/ordered_subsequence/README.md) | Test whether a series of required events appears in order, allowing unrelated events in between. |
| [Sorted Overlap Count](packages/sorted_overlap_count/README.md) | Count the multiset intersection of two sorted vectors while honoring repeated keys on both sides. |
| [First Inversion](packages/first_inversion/README.md) | Return the zero-based index of the first row that breaks ascending order, or minus one when sorted. |
| [Stable Rank](packages/stable_rank/README.md) | Return the zero-based ascending rank of one row, breaking ties by its original index. Invalid indices return minus one. |
| [Majority Index](packages/majority_index/README.md) | Find an index containing a strict majority using cancellation and a verification pass. Return minus one if none exists. |
| [Max Slice Sum](packages/max_slice_sum/README.md) | Find the largest contiguous sum in a numeric signal, allowing the empty slice with sum zero. |
| [Balance Index](packages/balance_index/README.md) | Find the first index where the sum of earlier values equals the sum of later values. Return minus one if none exists. |

## Audio and image processing

| Package | Purpose |
|---|---|
| [Zero Cross Count](packages/zero_cross_count/README.md) | Count sign changes in sampled audio, ignoring zero-valued plateaus. |
| [Signal Energy](packages/signal_energy/README.md) | Sum squared amplitudes of a finite signal block for comparing energy across equal-length windows. |
| [Peak Sample Index](packages/peak_sample_index/README.md) | Locate the first sample of greatest absolute magnitude, preserving the index for waveform annotation. Empty input returns minus one. |
| [Lag Product](packages/lag_product/README.md) | Compute the unnormalized autocorrelation sum at a nonnegative integer lag. A missing overlap contributes zero. |
| [Fir Point](packages/fir_point/README.md) | Evaluate one causal FIR output using taps in lag order and zero padding at the start of a signal. |
| [Median Three](packages/median_three/README.md) | Remove isolated impulses from a three-sample window by selecting its median, including ties. |
| [Pcm Sign Extend](packages/pcm_sign_extend/README.md) | Interpret an unsigned 16-bit PCM word as a signed sample. Values outside the word range return minus 32769. |
| [Pixel Luma](packages/pixel_luma/README.md) | Compute integer BT.601-style luma using fixed weights 77, 150 and 29 with nearest rounding. RGB channels must be bytes. |
| [Alpha Over Gray](packages/alpha_over_gray/README.md) | Composite one straight-alpha grayscale sample over an opaque background with nearest byte rounding. |
| [Row Stride Align](packages/row_stride_align/README.md) | Calculate padded scanline storage in bytes for a packed pixel format at a byte alignment. |

## Geometry, maps and layout

| Package | Purpose |
|---|---|
| [Turn Orientation](packages/turn_orientation/README.md) | Determine the direction of a planar turn from six coordinates. Returns one for counterclockwise, zero for collinear, minus one for clockwise. |
| [Polygon Double Area](packages/polygon_double_area/README.md) | Compute the absolute doubled area of a simple planar polygon from its vertex coordinates using the shoelace sum. |
| [Segment Distance Sq](packages/segment_distance_sq/README.md) | Return squared Euclidean distance from a point to a closed segment, including the zero-length case. |
| [Polyline Taxicab](packages/polyline_taxicab/README.md) | Measure total Manhattan travel along a rectilinear path. Mismatched coordinate arrays return minus one. |
| [Grid Cell Index](packages/grid_cell_index/README.md) | Map an in-bounds integer cell into a zero-based row-major array with explicit dimension checks. |
| [Tile Parent Id](packages/tile_parent_id/README.md) | Map a row-major square tile ID into its parent in an even-width tile level. Reject invalid IDs and odd widths. |
| [Longitude Delta](packages/longitude_delta/README.md) | Find the shortest signed longitude change in degrees in the half-open interval from minus 180 to 180. |
| [Point In Ring](packages/point_in_ring/README.md) | Apply an even-odd ray crossing test to an open or closed polygon ring. Supply a query off the boundary. |
| [Nearest Site](packages/nearest_site/README.md) | Find the first closest planar site by squared Euclidean distance. Return minus one for empty or mismatched coordinate arrays. |
| [Periodic Index](packages/periodic_index/README.md) | Wrap a signed pixel or lattice coordinate into a repeating axis of positive integer width. |

## Learning, forecasting and statistics

| Package | Purpose |
|---|---|
| [Absolute Error Mean](packages/absolute_error_mean/README.md) | Summarize average absolute deviation between paired targets and predictions. Empty or unequal batches return minus one. |
| [Symmetric Ape](packages/symmetric_ape/README.md) | Compute mean symmetric absolute percentage error on a 0 to 200 scale with zero contribution when both values are zero. |
| [Heldout Group](packages/heldout_group/README.md) | Identify the nth distinct group in first-seen order for leave-one-group-out validation. Return its first row index or minus one. |
| [Balanced Fold Start](packages/balanced_fold_start/README.md) | Locate the start row of a balanced contiguous validation fold, giving extra rows to earlier folds. Fold count itself returns the end sentinel. |
| [Pair Concordance](packages/pair_concordance/README.md) | Count concordant minus discordant unordered pairs for two ranked measurements. Ties contribute zero. |
| [Isotonic Breaks](packages/isotonic_breaks/README.md) | Count adjacent violations of a nondecreasing response curve before monotonic calibration. |
| [Gini Impurity](packages/gini_impurity/README.md) | Compute class impurity from nonnegative class counts. An empty or zero-mass histogram yields zero. |
| [Positive Rank Auc](packages/positive_rank_auc/README.md) | Compute binary ROC AUC by positive-negative score comparisons with half credit for ties. Undefined classes return minus one. |
| [Weighted Median Pos](packages/weighted_median_pos/README.md) | Select the first sorted value index whose cumulative nonnegative weight reaches half the total. Zero total returns minus one. |
| [Residual Bias](packages/residual_bias/README.md) | Measure signed mean prediction minus target for paired samples. An empty batch or mismatched lengths produces zero. |

## Commerce, allocation and measurement

| Package | Purpose |
|---|---|
| [Cart Discount](packages/cart_discount/README.md) | Calculate a minor-unit discount capped by both an offer maximum and the subtotal. Rates are whole basis points rounded down. |
| [Cash Rounding](packages/cash_rounding/README.md) | Round a nonnegative amount to the nearest cash increment, resolving exact halves upwards. |
| [Installment Piece](packages/installment_piece/README.md) | Distribute minor units across equal installments, assigning one extra unit to each earliest installment until the remainder is exhausted. |
| [Break Even Units](packages/break_even_units/README.md) | Calculate the first whole unit count whose positive contribution margin covers fixed overhead. Return minus one for a nonpositive margin. |
| [Tier Units](packages/tier_units/README.md) | Count units charged inside one progressive pricing tier with excluded lower and included upper cumulative boundaries. |
| [Unit Pack Waste](packages/unit_pack_waste/README.md) | Compute spare slots in the final shipping case when a nonnegative order is packed into equal-size cases. |
| [Inventory Days](packages/inventory_days/README.md) | Find the first demand period that cannot be filled from current stock. Return the number of fully served periods. |
| [Meter Consumption](packages/meter_consumption/README.md) | Compute consumption between two readings on a wrapping meter, assuming at most one wrap. Modulus is one beyond the largest reading. |
| [Shelf Life Pick](packages/shelf_life_pick/README.md) | Choose the earliest nonexpired lot with sufficient stock for an unsplit order. Ties preserve input order. |
| [Bin First Fit](packages/bin_first_fit/README.md) | Find the first container with remaining capacity for a nonnegative item. Return minus one if no container fits. |

## Data integrity, identifiers and formats

| Package | Purpose |
|---|---|
| [Luhn Digits](packages/luhn_digits/README.md) | Validate a sequence of decimal digits against the Luhn check digit, including its final digit. |
| [Isbn10 Check](packages/isbn10_check/README.md) | Validate ten ISBN-10 values in print order. Encode the final X as 10. |
| [Ean13 Digit](packages/ean13_digit/README.md) | Derive the EAN-13 check digit from exactly twelve decimal data digits. Invalid input returns minus one. |
| [Fletcher16 Bytes](packages/fletcher16_bytes/README.md) | Compute Fletcher-16 on byte values modulo 255. Invalid byte input returns minus one. |
| [Uleb Width](packages/uleb_width/README.md) | Determine the encoded byte length of a nonnegative integer in unsigned LEB128. |
| [Zigzag Encode](packages/zigzag_encode/README.md) | Map signed integers to their unsigned ZigZag representation for compact varints. Inputs must fit in signed 32 bits. |
| [Base64 Size](packages/base64_size/README.md) | Calculate the number of padded Base64 characters required for a known payload byte count. |
| [Utf8 Width](packages/utf8_width/README.md) | Return the byte width of a Unicode scalar encoded as UTF-8. Reject surrogate code points and values beyond Unicode. |
| [Byte Order U32](packages/byte_order_u32/README.md) | Decode four validated bytes beginning at an offset into an unsigned big-endian 32-bit value represented exactly in FP64. |
| [Packbits Extent](packages/packbits_extent/README.md) | Measure decoded length of a PackBits byte stream, checking run and literal boundaries. Header 128 is a no-op. |

## Systems, queues and reliability

| Package | Purpose |
|---|---|
| [Ring Occupancy](packages/ring_occupancy/README.md) | Count occupied slots in a one-empty-slot circular queue with wrapped read and write cursors. |
| [Serial Newer](packages/serial_newer/README.md) | Compare unsigned 32-bit serial numbers under half-range ordering. Equal and exactly half-range pairs return false. |
| [Buddy Order](packages/buddy_order/README.md) | Find the least buddy allocator order that holds a request in positive equal base blocks. Order zero uses one block. |
| [Cache Reuse Distance](packages/cache_reuse_distance/README.md) | Count distinct addresses since the previous identical reference to estimate LRU stack distance. A cold reference returns minus one. |
| [Rendezvous Winner](packages/rendezvous_winner/README.md) | Choose an available replica from precomputed rendezvous hash scores, resolving ties by lowest index. Positive flags indicate available replicas. |
| [Quorum Overlap](packages/quorum_overlap/README.md) | Calculate the minimum overlap between two successful quorum sets in a universe of distinct nodes. |
| [Burst Backlog](packages/burst_backlog/README.md) | Compute the peak queued work across synchronized arrivals followed by service at each time step. Return minus one for invalid counts. |
| [Missing Sequence](packages/missing_sequence/README.md) | Find the first missing ID starting at an expected ID in an ascending stream that may contain duplicates. |
| [Striped Owner](packages/striped_owner/README.md) | Map a logical block address to a disk in a round-robin stripe layout with configurable blocks per stripe. |
| [Deadline Miss Count](packages/deadline_miss_count/README.md) | Count jobs missing absolute deadlines on one nonpreemptive worker in the supplied dispatch order. |

## Calendar, time and scheduling

| Package | Purpose |
|---|---|
| [Weekday Mask Count](packages/weekday_mask_count/README.md) | Count allowed weekdays in a half-open span using a seven-value flag vector and the supplied starting weekday from zero to six. |
| [Month Span Days](packages/month_span_days/README.md) | Return the Gregorian length of a named month for positive civil years. Invalid months and years return minus one. |
| [Quarter Index](packages/quarter_index/README.md) | Map a calendar month to a one-based fiscal quarter for a configurable starting month. |
| [Next Cadence](packages/next_cadence/README.md) | Find the first cadence tick at or after a time, anchored to an initial tick. Period must be positive. |
| [Slot Conflict Count](packages/slot_conflict_count/README.md) | Count half-open reservations overlapping a proposed half-open time slot. Ignore empty reservations. |
| [First Free Gap](packages/first_free_gap/README.md) | Find the first start time that fits a duration past sorted, possibly overlapping reservations. Ignore empty reservations. |
| [Clock Unwrap](packages/clock_unwrap/README.md) | Convert a wrapped time-of-day to the earliest absolute minute at or after a reference minute, using a fixed 1440-minute day. |
| [Session Count](packages/session_count/README.md) | Count activity sessions in a sorted event timeline. A gap strictly greater than the timeout starts a new session. |
| [Coverage Minutes](packages/coverage_minutes/README.md) | Sum occupied minutes over sorted nonoverlapping activity intervals clipped to a reporting window. |
| [Periodic Overlap](packages/periodic_overlap/README.md) | Measure minutes in a recurring daily window, including windows that cross midnight, within one specified minute-of-day interval. Equal daily endpoints mean an empty window. |

## Scientific and numerical methods

| Package | Purpose |
|---|---|
| [Euclid Gcd](packages/euclid_gcd/README.md) | Find the greatest common divisor of two nonnegative integral measurements using Euclid's remainder algorithm. |
| [Integer Sqrt](packages/integer_sqrt/README.md) | Return the exact floor of the square root of a nonnegative integer using division-safe binary search. |
| [Horner Eval](packages/horner_eval/README.md) | Evaluate polynomial coefficients supplied from highest to lowest degree. An empty polynomial evaluates to zero. |
| [Piecewise Interp](packages/piecewise_interp/README.md) | Linearly interpolate between sorted strictly increasing knots, extending constant values past both ends. Supply matching nonempty arrays. |
| [Central Slope](packages/central_slope/README.md) | Estimate a centered finite-difference slope at an interior sample of uniformly spaced data. Invalid positions or spacing return zero. |
| [Simpson Uniform](packages/simpson_uniform/README.md) | Integrate an odd number of at least three equally spaced samples with composite Simpson weights. Invalid grids return zero. |
| [Dot Kahan](packages/dot_kahan/README.md) | Accumulate a dot product with compensated summation for bounded finite inputs. Mismatched arrays return zero. |
| [Matrix Diag Sum](packages/matrix_diag_sum/README.md) | Sum the principal diagonal of a rectangular row-major matrix after validating its flattened length. |
| [Newton Step](packages/newton_step/README.md) | Apply one scalar Newton update to a root estimate with a caller-supplied derivative. Preserve the estimate for a zero derivative. |
| [Mean Abs Step](packages/mean_abs_step/README.md) | Measure average absolute change between successive readings, yielding zero for a series with fewer than two observations. |

## Testing, documents and accessible interfaces

| Package | Purpose |
|---|---|
| [Tab Column](packages/tab_column/README.md) | Advance a zero-based text column to the next tab stop for a positive tab width. |
| [Widow Split](packages/widow_split/README.md) | Choose the largest paragraph prefix that fits while leaving a minimum count on each side. Zero means defer the paragraph to the next page. |
| [Utf16 Units](packages/utf16_units/README.md) | Count UTF-16 code units for an array of Unicode scalar values and reject malformed scalar values. |
| [Rle Encoded Pairs](packages/rle_encoded_pairs/README.md) | Count count-value runs required for a bounded run-length encoding, splitting long repeated runs at the configured maximum. |
| [Sequence Edit Distance](packages/sequence_edit_distance/README.md) | Compute unit-cost Levenshtein distance between two token ID sequences using one dynamic programming row. |
| [Bracket Depth](packages/bracket_depth/README.md) | Check a stream encoded as plus one for open and minus one for close and return maximum balanced nesting. Reject premature closes and unfinished groups. |
| [Test Streak](packages/test_streak/README.md) | Find the longest consecutive run of failures in test results encoded as zero for pass and one for failure. |
| [Test Flips](packages/test_flips/README.md) | Count observed pass-to-fail or fail-to-pass transitions across reruns of one test. Reject nonbinary results. |
| [Assert Close Count](packages/assert_close_count/README.md) | Count coordinate deviations exceeding an absolute plus relative reference tolerance. Reject unequal vectors or negative tolerances. |
| [Focus Next Enabled](packages/focus_next_enabled/README.md) | Return the next enabled control index in a circular tab order. Return minus one when every control is disabled or the starting index is invalid. |
