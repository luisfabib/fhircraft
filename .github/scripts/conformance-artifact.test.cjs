"use strict";

const { test } = require("node:test");
const assert = require("node:assert/strict");
const { selectArtifact } = require("./conformance-artifact.cjs");

test("selects newest nonexpired artifact from a completed matching run", () => {
  const runs = [{ id: 1, status: "completed" }, { id: 2, status: "in_progress" }];
  const artifact = (id, run, date, expired = false, name = "results") => ({
    id, name, created_at: date, expired, workflow_run: { id: run },
  });
  const artifacts = [
    artifact(1, 1, "2026-01-01"),
    artifact(2, 1, "2026-01-02", true),
    artifact(3, 2, "2026-01-03"),
    artifact(4, 3, "2026-01-04"),
    artifact(5, 1, "2026-01-05", false, "other"),
    artifact(6, 1, "2026-01-02"),
  ];
  assert.equal(selectArtifact(artifacts, runs, "results").id, 6);
});

test("returns undefined when no eligible artifact is available", () => {
  assert.equal(selectArtifact([{ name: "results", expired: false }], [], "results"), undefined);
});
