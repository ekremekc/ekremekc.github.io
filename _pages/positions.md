---
permalink: /positions/
title: "Graduate Positions"
author_profile: true
---

<style>
  /* Keep headings below the fixed menu bar when a section link is opened */
  .page__content h1, .position { scroll-margin-top: 80px; }
  /* Ticks and crosses */
  .yes, .no { font-size: 1.3em; font-weight: bold; }
  .yes { color: #2e9e44; }
  .no { color: #d32f2f; }
  /* Programs table: blue line above the MSc columns, orange above the PhD column */
  .programs th:not(:first-child) { border-top: 4px solid #52adc8; }
  .programs th:last-child { border-top-color: #e67e22; }
  /* Collapsible positions */
  .position { margin: 1em 0; border: 1px solid var(--global-border-color); border-left: 4px solid #52adc8; border-radius: 4px; }
  .position summary { padding: 0.75em 1em; cursor: pointer; text-align: left; }
  .position summary:hover .position__title { text-decoration: underline; }
  .position__title { font-weight: bold; }
  .position__duration { display: block; margin-left: 1.1em; font-size: 0.8em; opacity: 0.8; }
  .position__details { padding: 0.75em 1em; border-top: 1px solid var(--global-border-color); }
  .position__details > :last-child { margin-bottom: 0; }
</style>

{% assign adm = site.data.admissions %}

I supervise MSc and PhD students in Mechanical Engineering (ME), and MSc students in Computational Science and Engineering (CSE), at Boğaziçi University. This page covers open positions, programs, key dates and how to apply.

# Open positions

Please contact me at [ekrem.ekici@bogazici.edu.tr](mailto:ekrem.ekici@bogazici.edu.tr) about current opportunities.

{% comment %} Collapsible position template: to use it, delete this line and the "endcomment" line below.
<details class="position">
<summary><span class="position__title">[Example] PhD: Title of the position</span> <span class="position__duration">Duration: 4 years · Start: to be announced</span></summary>
<div class="position__details" markdown="1">

**About the project**

Two or three sentences about the problem, why it matters and what the student will do.

* **Program:** PhD in Mechanical Engineering
* **Methods:** for example, finite element modelling and optimization
* **Funding:** to be announced

**What I am looking for**

* Background or degree needed
* Skills that would help, such as Python

**How to apply**

1. Email me at [ekrem.ekici@bogazici.edu.tr](mailto:ekrem.ekici@bogazici.edu.tr) with the position title in the subject. Attach your CV and transcript.
2. If we agree to go ahead, apply to the program by **{{ adm.closes }}**, following the steps in [How to apply](#how-to-apply).

</div>
</details>
{% endcomment %}

# Graduate programs

<div class="programs" markdown="1">

| | [MSc in CSE](https://registration.bogazici.edu.tr/ais/program/225) | [MSc in ME](https://registration.bogazici.edu.tr/ais/program/31) | [PhD in ME](https://registration.bogazici.edu.tr/ais/program/32) |
|:--|:-:|:-:|:-:|
| Quota | {{ adm.cse_msc.quota }} | {{ adm.me_msc.quota }} | {{ adm.me_phd.quota }} |
| Minimum GPA | {{ adm.cse_msc.gpa }} | {{ adm.me_msc.gpa }} | {{ adm.me_phd.gpa }} |
| Minimum [ALES](https://www.osym.gov.tr/Sayfa/SinavTakvimi) or GRE | ALES {{ adm.cse_msc.ales }} or GRE {{ adm.cse_msc.gre }} | ALES {{ adm.me_msc.ales }} or GRE {{ adm.me_msc.gre }} | ALES {{ adm.me_phd.ales }} or GRE {{ adm.me_phd.gre }} |
| [Proof of English](#english-requirements) | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
| [YDS 55 or equivalent](#english-requirements) | <span class="no">✗</span> | <span class="no">✗</span> | <span class="yes">✓</span> |
| Official transcript | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
| Diploma or expected-graduation letter | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
| Two reference letters | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
| Statement of purpose | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
| Disciplinary record (for degrees from Türkiye only) | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
| Support letter from me | <span class="yes">✓</span>\* | <span class="no">✗</span> | <span class="no">✗</span> |

</div>

\* Please **contact me first** for the support letter. Quotas are for the whole program, not for my group. See the [official list](https://adaylar.bogazici.edu.tr/en-EN/Page/ApplicationDocuments/Graduate) for document details and exemptions.

<details class="position" id="english-requirements">
<summary><span class="position__title">English requirements</span></summary>
<div class="position__details" markdown="1">

For the MSc, you need one minimum score from the "Proof of English" column. For the PhD, you need to meet both columns, with one exam or two.

| Exam | Proof of English (MSc and PhD) | YDS 55 or equivalent (PhD only) |
|:--|:-:|:-:|
| TOEFL iBT, taken at a test center (Home Edition is not accepted) | 4.5 overall and in each section | <span class="yes">✓</span> |
| CAE | C | <span class="yes">✓</span> |
| IELTS Academic | 6.5 overall and in writing | <span class="no">✗</span> |
| [BUEPT](https://yadyok.bogazici.edu.tr/en/pages/buept/2440) | C | <span class="no">✗</span> |
| [YDS](https://www.osym.gov.tr/SinavGrubu/Index/7), [e-YDS](https://www.osym.gov.tr/elektronik-yabanci-dil-sinavi-eyds), [YÖKDİL](https://www.osym.gov.tr/SinavGrubu/Index/12) or [e-TEP](https://www.osym.gov.tr/SinavGrubu/Index/1) | <span class="no">✗</span> | <span class="yes">✓</span> |

**International PhD applicants:** I strongly recommend taking TOEFL iBT or CAE, because a high enough score can meet both. YDS, e-YDS, YÖKDİL and e-TEP must be in a language other than your mother tongue.

See the [ÖSYM exam calendar](https://www.osym.gov.tr/Sayfa/SinavTakvimi) for YDS, e-YDS, YÖKDİL and e-TEP dates.

</div>
</details>

# Key dates

| {{ adm.term }} | Date |
|:--|:--|
| Online applications open | {{ adm.opens }} |
| Online applications close | {{ adm.closes }} |
| BUEPT English exam | {{ adm.buept }} |
| Program exams and interviews | {{ adm.exams }} |
| Registration (primary list) | {{ adm.registration }} |

**Please double-check on the official pages:** [ME](https://adaylar.bogazici.edu.tr/en-EN/Page/Admissions/Graduate/Mechanical_Engineering), [CSE](https://adaylar.bogazici.edu.tr/en-EN/Page/Admissions/Graduate/computational_science_and_Engineering).

# How to apply

1. **Email me** your CV and transcript, and propose your research project.
2. **Prepare your documents** (see the [table above](#graduate-programs)).
3. **Apply** through the [university's online system](https://registration.bogazici.edu.tr/BUIS/BUISAPPS/GradApplication.aspx).
4. **Attend** the program's exam or interview.

# International Students

**I am still drafting this section, so the information below may change.**
{: style="color: #d32f2f;"}

International students are welcome. The online system, dates and minimum criteria are the same.

<details class="position">
<summary><span class="position__title">What is different for international students</span></summary>
<div class="position__details" markdown="1">

* **Graduate exam:** GRE is accepted instead of ALES. Scores must be sent directly to Boğaziçi University (code: 3205).
* **Degrees from abroad:** you need a certificate of recognition from the Turkish Council of Higher Education (YÖK), but no disciplinary record.
* **English:** see [English requirements](#english-requirements) above, especially for the PhD.
* **Application fee:** USD 10 per program, excluding bank charges.
* **Tuition:** USD 300 per semester, excluding bank charges (see [Tuition and Fees](https://ogrenciler.bogazici.edu.tr/en/pages/tuition-and-fees/8078)).
* **After admission:** see the pages on [visas](https://intl.bogazici.edu.tr/en/pages/visa/11491) and [residence permits](https://intl.bogazici.edu.tr/en/pages/the-student-residence-permit/11494). You need a permit to stay longer than 90 days.
* **Questions:** [globalstudents@bogazici.edu.tr](mailto:globalstudents@bogazici.edu.tr)

</div>
</details>

<script>
  // Open a collapsed pane when a link points to it
  function openLinkedPane() {
    var pane = document.getElementById(location.hash.slice(1));
    if (pane && pane.tagName === "DETAILS") { pane.open = true; }
  }
  window.addEventListener("hashchange", openLinkedPane);
  document.querySelectorAll('a[href="#english-requirements"]').forEach(function (link) {
    link.addEventListener("click", function () { document.getElementById("english-requirements").open = true; });
  });
  openLinkedPane();
</script>
