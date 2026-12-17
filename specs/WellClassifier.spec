SERVICE ENV/WellClassifier
  SEQUENCE ClampAndHighWaterAlarm
    ENV.MEASURE(RawLevelPct := 30) -> WellClassifier.CLASSIFIED(LevelPct := 30, HighAlarm := FALSE);
    ENV.MEASURE(RawLevelPct := 92) -> WellClassifier.CLASSIFIED(LevelPct := 92, HighAlarm := TRUE);
    ENV.MEASURE(RawLevelPct := 120) -> WellClassifier.CLASSIFIED(LevelPct := 100, HighAlarm := TRUE);
  END_SEQUENCE
END_SERVICE
