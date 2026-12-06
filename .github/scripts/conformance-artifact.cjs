"use strict";

function selectArtifact(artifacts, runs, name) {
  const completed = new Set(
    runs.filter(run => run.status === "completed").map(run => run.id)
  );
  return artifacts
    .filter(artifact =>
      artifact.name === name &&
      !artifact.expired &&
      artifact.workflow_run &&
      completed.has(artifact.workflow_run.id)
    )
    .sort((a, b) => b.created_at.localeCompare(a.created_at) || b.id - a.id)[0];
}

module.exports = { selectArtifact };
