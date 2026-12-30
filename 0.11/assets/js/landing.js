/* Fhircraft landing page behaviour.
   Runs only inside elements with class "fhc"; no globals, no ids. */
(function () {
  "use strict";
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches;

  function init(root) {
    if (root.dataset.fhcInit) return;
    root.dataset.fhcInit = "1";
    var $ = function (name) { return root.querySelector('[data-fhc="' + name + '"]'); };
    var all = function (sel) { return root.querySelectorAll(sel); };

    /* ---------- hero terminal ---------- */
    var code = $("code"), out = $("out"), run = 0;
    var sleep = function (ms) { return new Promise(function (r) { setTimeout(r, reduce ? 0 : ms); }); };
    var alive = function (id) { return id === run && root.isConnected; };
    var K = function (t) { return '<span class="fhc-k">' + t + "</span>"; };
    var S = function (t) { return '<span class="fhc-s">' + t + "</span>"; };
    var C = function (t) { return '<span class="fhc-c">' + t + "</span>"; };
    var F = function (t) { return '<span class="fhc-f">' + t + "</span>"; };

    var lines = [
      K("from") + " fhircraft " + K("import") + " FHIRModelFactory",
      "",
      "factory = " + F('FHIRModelFactory(') + "fhir_release=" + S('"R5"') + ")",
      "",
      "IPSPatient = " + "factory." + F("build") + "(",
      "    canonical_url=" + S('"http://hl7.org/fhir/uv/ips/StructureDefinition/Patient-uv-ips"'),
      ")",
      "",
      "patient = " + F("IPSPatient") + "(",
      "    name=[{" + S('"family"') + ": " + S('"Doe"') + "}],",
      "    birthDate=None," + C(" # invalid"),
      "    gender=" + S('"male"') + ",",
      ")"
    ];
    var fixed = "    birthDate=" + S('"1990-02-28"') + ",  " + C("# fixed");
    var extra = [
      "family = patient." + F("query") + "(" + S('"Patient.name.family"') + ")." + F("single") + "()"
    ];
    var extra2 = [
      "patient." + F("patch") + "." + F("add") + "(" + S('"Patient.name.given"') + ", " + S('"John"')  + ")"
    ];
    // index of the line that gets corrected, found by content so edits to `lines` can't break it
    var bad = lines.findIndex(function (l) { return l.indexOf("# invalid") > -1; });

    function render(arr, caret) {
      code.innerHTML = arr.join("\n") + (caret ? '<span class="fhc-caret"></span>' : "");
    }
    function show(cls, html) {
      out.className = "fhc-out fhc-mono fhc-" + cls + " fhc-show";
      out.innerHTML = html;
    }
    // types the visible characters of one HTML line in place;
    // `before` / `after` are the lines above and below it
    async function typeLine(html, id, before, after) {
      after = after || [];
      var inTag = false, buf = "";
      for (var i = 0; i < html.length; i++) {
        var ch = html[i];
        buf += ch;
        if (ch === "<") inTag = true;
        if (ch === ">") { inTag = false; continue; }
        if (!inTag) {
          if (!alive(id)) return false;
          render(before.concat([buf], after), true);
          await sleep(14);
        }
      }
      return true;
    }
    async function play() {
      var id = ++run;
      out.className = "fhc-out fhc-mono";
      out.innerHTML = "";
      code.innerHTML = '<span class="fhc-caret"></span>';
      var resultOK = '✓ FHIRPath Query Successful: ' + S('"Doe"');
      var resultOK2 = '✓ FHIRPath Update Successful';
      if (reduce) {
        var final = lines.map(function (l, i) { return i === bad ? fixed : l; });
        render(final.concat([""], extra), false);
        show("ok", resultOK);
        return;
      }
      var done = [];
      for (var i = 0; i < lines.length; i++) {
        if (!(await typeLine(lines[i], id, done))) return;
        done.push(lines[i]);
        render(done, true);
        await sleep(lines[i] === "" ? 120 : 50);
      }
      await sleep(500); if (!alive(id)) return;
      show("err", "ValidationError: 1 validation error for IPSPatient<br>birthDate is required");
      await sleep(2300); if (!alive(id)) return;
      out.className = "fhc-out fhc-mono";
      // retype the bad line in place, keeping the lines below it on screen
      if (!(await typeLine(fixed, id, done.slice(0, bad), done.slice(bad + 1)))) return;
      done[bad] = fixed;
      render(done, false);
      await sleep(450); if (!alive(id)) return;
      show("ok", '✓ Patient is valid &nbsp;<span class="fhc-c">patient.model_dump_json()</span>');
      await sleep(1600); if (!alive(id)) return;
      out.className = "fhc-out fhc-mono";
      done.push("");
      for (var j = 0; j < extra.length; j++) {
        if (!(await typeLine(extra[j], id, done))) return;
        done.push(extra[j]);
        render(done, true);
        await sleep(60);
      }
      render(done, false);
      await sleep(500); if (!alive(id)) return;
      show("ok", resultOK);
      await sleep(1600);
      for (var j = 0; j < extra2.length; j++) {
        if (!(await typeLine(extra2[j], id, done))) return;
        done.push(extra2[j]);
        render(done, true);
        await sleep(500);
      }
      show("ok", resultOK2);
      await sleep(1000); if (!alive(id)) return;
      out.className = "fhc-out fhc-mono";
    }
    $("replay").onclick = play;
    play();

    /* ---------- live badges ---------- */
    function liveBadge(name, url, pick) {
    var el = root.querySelector('[data-fhc-badge="' + name + '"]');
    if (!el) return;
    var label = el.querySelector("i"), key = "fhc-badge-" + name;
    var apply = function (r) {
        label.textContent = r.text;
        if (r.state) el.setAttribute("data-state", r.state);
    };
    try { var hit = sessionStorage.getItem(key); if (hit) { apply(JSON.parse(hit)); return; } } catch (e) {}
    fetch(url, { headers: { Accept: "application/json" } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (d) {
        var r = pick(d);
        if (!r) return;
        apply(r);
        try { sessionStorage.setItem(key, JSON.stringify(r)); } catch (e) {}
        })
        .catch(function () { /* keep the fallback text */ });
    }

    liveBadge("release", "https://pypi.org/pypi/fhircraft/json", function (d) {
    return { text: "v" + d.info.version };
    });

    liveBadge("ci",
    "https://api.github.com/repos/luisfabib/fhircraft/actions/workflows/CI.yaml/runs?branch=main&event=push&status=completed&per_page=1",
    function (d) {
        var run = d.workflow_runs && d.workflow_runs[0];
        if (!run) return null;
        return run.conclusion === "success"
        ? { text: "passing", state: "pass" }
        : { text: "failing", state: "fail" };
    });

    /* ---------- pointer glow (hero) and spotlight (tiles) ---------- */
    var hero = root.querySelector(".fhc-hero");
    if (hero && !reduce) {
      hero.addEventListener("pointermove", function (e) {
        var r = hero.getBoundingClientRect();
        hero.style.setProperty("--fhc-mx", (e.clientX - r.left) + "px");
        hero.style.setProperty("--fhc-my", (e.clientY - r.top) + "px");
      });
    }
    all(".fhc-tile").forEach(function (t) {
      t.addEventListener("pointermove", function (e) {
        var r = t.getBoundingClientRect();
        t.style.setProperty("--fhc-x", (e.clientX - r.left) + "px");
        t.style.setProperty("--fhc-y", (e.clientY - r.top) + "px");
      });
    });

    /* ---------- feature tile controls ---------- */
    function pop(el) { el.classList.remove("fhc-pop"); void el.offsetWidth; el.classList.add("fhc-pop"); }
    function seg(name, fn) {
      var bs = all('[data-fhc-seg="' + name + '"] button');
      bs.forEach(function (b) {
        b.onclick = function () {
          bs.forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
          fn(b.dataset.v);
        };
      });
    }
    var rels = all('[data-fhc="rel"]');
    seg("rel", function (v) {
    rels.forEach(function (el) { el.textContent = v; pop(el); });
    });

    var FP = {
      name: ["name.where(use = 'official').family", "Doe"],
      dob: ["birthDate.year", "1990"],
      mail: ["telecom.where(system='email').value", "jane@doe.org"]
    };
    var fq = $("fpq"), fr = $("fpr");
    seg("fp", function (v) {
      fq.textContent = '"' + FP[v][0] + '"';
      fr.innerHTML = '<span class="fhc-c">→</span> ';
      fr.appendChild(document.createTextNode(FP[v][1]));
      pop(fr);
    });

    var AR = {
      loc: [S('"./specs/"'), C("# offline, nothing leaves your network")],
      rem: [S('"https://hl7.org/fhir/R5/"'), C("# always current, zero setup")],
      hyb: [S('"./specs/"') + ", fallback=" + S('"https://hl7.org/fhir/R5/"'), C("# local first, remote when needed")]
    };
    var ac = $("arc");
    function arch(v) { ac.innerHTML = "source = " + AR[v][0] + "\n" + AR[v][1]; pop(ac); }
    seg("ar", arch);
    arch("loc");

    /* ---------- install tabs + copy ---------- */
    var cmd = $("cmd"), copy = $("copy"), tabs = all("[role=tab]");
    tabs.forEach(function (t) {
      t.onclick = function () {
        tabs.forEach(function (x) { x.setAttribute("aria-selected", x === t); });
        cmd.textContent = t.dataset.c;
      };
    });
    copy.onclick = function () {
      var done = function () { copy.textContent = "Copied"; setTimeout(function () { copy.textContent = "Copy"; }, 1600); };
      try { navigator.clipboard.writeText(cmd.textContent).then(done, done); } catch (e) { done(); }
    };
  }

  function boot() { document.querySelectorAll(".fhc").forEach(init); }

  // Zensical / Material instant navigation re-emits document$ on every page load
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(boot);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
