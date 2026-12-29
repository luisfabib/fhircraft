---
hide:
  - navigation
  - toc
---
<style>
.md-main__inner, .md-content__inner {
    margin: 0;
    padding: 0;
}    
</style>
<div class="fhc">
<section class="fhc-hero">
<div class="fhc-hero-grid">
<div>
<img src="assets/images/logo-banner.png" class="fhc-brand light" width="520" height="200">
<img src="assets/images/logo-banner-dark.png" class="fhc-brand dark" width="520" height="200">
<h1 class="fhc-rise">Build FHIR apps on Python models you can trust</h1>
<p class="fhc-lede fhc-rise">Open-source, Pythonic FHIR development with type safety and modern tooling, powered by Pydantic.</p>
<div class="fhc-cta fhc-rise">
<a class="fhc-btn fhc-primary" href="user-guide/overview">Get started</a>
<a class="fhc-btn" href="#fhc-install">Install</a>
</div>
<div class="fhc-badges fhc-rise fhc-mono">
<span data-fhc-badge="ci"><b>CI</b><i>status</i></span><span data-fhc-badge="release"><b>Release</b><i>latest</i></span><span><b>Pydantic</b><i>v2</i></span><span><b>FHIR</b><i>R4 R4B R5</i></span><a href="conformance/fhirpath/" title="Conforms to FHIRPath v3.0.0: passes every assessed case of the official HL7 test suites"><b>FHIRPath</b><i>v3.0.0 ✓</i></a><span><b>License</b><i>MIT</i></span>
</div>
</div>
<div class="fhc-term fhc-rise" aria-label="Animated example of Fhircraft validating a Patient resource and running a FHIRPath query">
<div class="fhc-bar fhc-mono"><i></i><i></i><i></i><span>patient.py</span><button type="button" data-fhc="replay">Replay</button></div>
<div class="fhc-code fhc-mono" data-fhc="code" aria-live="off"></div>
<div class="fhc-out fhc-mono" data-fhc="out" role="status"></div>
</div>
</div>
</section>
<section class="fhc-sec" id="fhc-features">
<h2>Why choose Fhircraft?</h2>
<p class="fhc-sub">Validate resources, query them with FHIRPath and map between them in plain Python. No FHIR server required.</p>
<div class="fhc-bento">
<div class="fhc-tile">
<h3><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/></svg>Type safety and validation</h3>
<p>Generate validated Pydantic models from FHIR specifications. Catch data errors at development time, not in production.</p>
<div class="fhc-mini fhc-mono"><span class="fhc-c"># Your editor and Pydantic both flag this</span>
<span class="fhc-f">Patient</span>(name=<span class="fhc-squig"><span class="fhc-f">HumanName</span>(family="Doe")</span>)
<span class="fhc-msg">✕ Patient.name must be a list of HumanName</span></div>
</div>

<div class="fhc-tile">

<h3><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/></svg>Multi-release support</h3>
<p>Work with FHIR R4, R4B and R5. Switch versions as your project requires.</p>

<div class="fhc-seg" data-fhc-seg="rel" role="group" aria-label="FHIR release"><button type="button" aria-pressed="false" data-v="R4">R4</button><button type="button" aria-pressed="false" data-v="R4B">R4B</button><button type="button" aria-pressed="true" data-v="R5">R5</button></div>

<div class="fhc-mini fhc-mono"><span class="fhc-k">from</span> fhircraft <span class="fhc-k">import</span> <span data-fhc="rel">R5</span>
instance = <span data-fhc="rel">R5</span>.Observation.<span class="fhc-f">model_validate</span>(data)</div>

</div>

<div class="fhc-tile">

<h3><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 4h4a3 3 0 0 1 3 3v3H9a3 3 0 0 0-3 3v1H5a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3h3Z"/><path d="M16 20h-4a3 3 0 0 1-3-3v-3h6a3 3 0 0 0 3-3V10h1a3 3 0 0 1 3 3v4a3 3 0 0 1-3 3Z"/></svg>Pythonic FHIR development</h3>
<p>Use familiar Python patterns. No complex FHIR server infrastructure to learn.</p>

<div class="fhc-mini fhc-mono"><span class="fhc-k">for</span> name <span class="fhc-k">in</span> patient.name:
    full = <span class="fhc-k">f</span><span class="fhc-s">"</span>{name.family}<span class="fhc-s">, </span>{' '.join(name.given)}<span class="fhc-s">"</span>
<span class="fhc-c">→ Smith, Johnny</span>
<span class="fhc-c">→ Smith, John Doe</span></div>

</div>

<div class="fhc-tile">
<h3><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h8l4 4v6"/><path d="M6 3v18h6"/><circle cx="16" cy="17" r="3"/><path d="m18.2 19.2 2.3 2.3"/></svg>FHIRPath integration</h3>
<p>Query and validate FHIR data with FHIRPath, fully integrated with Python. Conforms to FHIRPath v3.0.0 and passes every assessed case of the official HL7 test suites. <a class="fhc-tile-link" href="conformance/fhirpath/">See the conformance results</a></p>
<div class="fhc-seg" data-fhc-seg="fp" role="group" aria-label="Example query"><button type="button" aria-pressed="true" data-v="name">family name</button><button type="button" aria-pressed="false" data-v="dob">birth date</button><button type="button" aria-pressed="false" data-v="mail">email</button></div>

<div class="fhc-mini fhc-mono">fhirpath = <span class="fhc-s" data-fhc="fpq">"name.where(use='official').family"</span>
patient.<span class="fhc-f">query</span>(fhirpath).<span class="fhc-f">single</span>()
<span class="fhc-c"><span data-fhc="fpr">→ Doe</span></span></div>

</div>
<div class="fhc-tile">
<h3><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/></svg>Flexible architecture</h3>
<p>Use local files for security, remote URLs for convenience, or a hybrid approach for production systems.</p>
<div class="fhc-seg" data-fhc-seg="ar" role="group" aria-label="Source"><button type="button" aria-pressed="true" data-v="loc">Local files</button><button type="button" aria-pressed="false" data-v="rem">Remote URLs</button><button type="button" aria-pressed="false" data-v="hyb">Hybrid</button></div>
<div class="fhc-mini fhc-mono" data-fhc="arc"></div>
</div>
<div class="fhc-tile">
<h3><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h14m-4-4 4 4-4 4M20 16H6m4-4-4 4 4 4"/></svg>Mapping integration</h3>
<p>Use the FHIR Mapping Language to define conversions between FHIR or legacy resources, fully in Python.</p>
<div class="fhc-mini fhc-mono fhc-flow"><div class="fhc-src"><span>Legacy.given_name</span><span>Legacy.surname</span></div><svg viewBox="0 0 80 74" preserveAspectRatio="none" aria-hidden="true"><path class="fhc-line" d="M2 17C34 17 42 37 68 37"/><path class="fhc-line" d="M2 57C34 57 42 37 68 37"/><path d="m62 32 7 5-7 5"/></svg><span>Patient.name</span></div></div>
</div>
</section>
<section class="fhc-sec" id="fhc-install">
<h2>Install in one line</h2>
<p class="fhc-sub">Fhircraft works with the package manager you already use.</p>
<div class="fhc-tabs" role="tablist" aria-label="Package manager">
<button type="button" role="tab" aria-selected="true" data-c="pip install fhircraft">pip</button>
<button type="button" role="tab" aria-selected="false" data-c="poetry add fhircraft">Poetry</button>
<button type="button" role="tab" aria-selected="false" data-c="uv add fhircraft">uv</button>
<button type="button" role="tab" aria-selected="false" data-c="pipenv install fhircraft">pipenv</button>
</div>
<div class="fhc-cmd fhc-mono"><span class="fhc-cmd-text" data-fhc="cmd">pip install fhircraft</span><button type="button" data-fhc="copy">Copy</button></div>
<p class="fhc-note">For more options, see the <a href="quickstart/installation/">installation guide</a>.</p>
</section>
<section class="fhc-sec fhc-end">
<h2>Ready to build with FHIR?</h2>
<div class="fhc-cta">
<a class="fhc-btn fhc-primary" href="user-guide/overview">Read the guide</a>
<a class="fhc-btn" href="reference/fhir-resources-base/">Technical reference</a>
<a class="fhc-btn" href="https://github.com/luisfabib/fhircraft">GitHub</a>
</div>
</section>
</div>
