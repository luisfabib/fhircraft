"use strict";

const { test } = require("node:test");
const assert = require("node:assert/strict");
const { publish } = require("./conformance-publish.cjs");

function fakeGitHub({ issues = [], comments = {}, missingLabels = [] } = {}) {
  const calls = [];
  const listForRepo = () => {};
  const listComments = () => {};
  const github = {
    paginate: async (method, args) => {
      calls.push(["paginate", method === listForRepo ? "issues" : "comments", args]);
      return method === listForRepo ? issues : comments[args.issue_number] || [];
    },
    rest: {
      issues: {
        listForRepo, listComments,
        getLabel: async args => {
          calls.push(["getLabel", args]);
          if (missingLabels.includes(args.name)) throw Object.assign(new Error("not found"), { status: 404 });
        },
        createLabel: async args => calls.push(["createLabel", args]),
        create: async args => { calls.push(["create", args]); return { data: { number: 42 } }; },
        addLabels: async args => calls.push(["addLabels", args]),
        createComment: async args => calls.push(["createComment", args]),
      },
    },
  };
  return { github, calls };
}

const draft = { title: "Test", body: "result\n" };
const issue = { title: "Test", number: 1, labels: [{ name: "conformance" }] };
const run = (github, drafts) => publish({
  github, drafts, owner: "owner", repo: "repo", log: () => {}, sleep: async () => {},
});

test("creates an issue with both labels and ignores pull requests", async () => {
  const { github, calls } = fakeGitHub({
    issues: [{ ...issue, pull_request: {} }], missingLabels: ["bot:issue"],
  });
  await run(github, [draft]);
  assert.equal(calls.filter(call => call[0] === "createLabel").length, 1);
  assert.deepEqual(calls.find(call => call[0] === "create")[1].labels, ["conformance", "bot:issue"]);
  assert.equal(calls.find(call => call[0] === "create")[1].body, draft.body);
});

test("labels matching issue and comments only if no exact comment exists", async () => {
  const { github, calls } = fakeGitHub({
    issues: [issue], comments: { 1: [{ body: "result" }, { body: "another" }] },
  });
  await run(github, [draft]);
  assert.deepEqual(calls.find(call => call[0] === "addLabels")[1].labels, ["bot:issue"]);
  assert.equal(calls.find(call => call[0] === "createComment")[1].body, draft.body);
});

test("suppresses duplicate comments anywhere in paginated results", async () => {
  const { github, calls } = fakeGitHub({
    issues: [issue], comments: { 1: [{ body: "other" }, { body: draft.body }] },
  });
  await run(github, [draft]);
  assert.equal(calls.filter(call => call[0] === "createComment").length, 0);
  assert.equal(calls.find(call => call[0] === "paginate" && call[1] === "comments")[2].per_page, 100);
});

test("rejects ambiguous existing issue titles and duplicate drafts before mutation", async () => {
  const { github, calls } = fakeGitHub({ issues: [issue, { ...issue, number: 2 }] });
  await assert.rejects(run(github, [draft]), /Multiple open issues/);
  assert.equal(calls.filter(call => call[0] !== "paginate").length, 0);
  await assert.rejects(run(github, [draft, draft]), /Duplicate draft title/);
});

test("surfaces API errors and rejects malformed drafts", async () => {
  const { github } = fakeGitHub();
  github.rest.issues.getLabel = async () => { throw Object.assign(new Error("forbidden"), { status: 403 }); };
  await assert.rejects(run(github, [draft]), /forbidden/);
  await assert.rejects(run(github, [{ title: "x", body: "" }]), /nonempty/);
  await run(github, []);
});
