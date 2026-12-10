- tollbooth-dpyc 0.138.0 → 0.139.0. Ledger notarization is removed. The tools
  `notarize_ledger`, `get_notarization_proof` and `list_notarizations`, the
  modules `tollbooth.ots` and `tollbooth.tools.notarization`, the
  `OperatorRuntime` and `TollboothConfig` arguments `ots_enabled` and
  `ots_calendars`, and the empty `ots` extra are gone. Passing those
  arguments raises `TypeError`. Purser did not pass them. Schema preparation
  is version 7 and no longer creates the `anchors` table; existing tables
  are not dropped. The test stub for `fire_and_forget_notarize_if_stale`
  is removed with the method.
