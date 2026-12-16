---
permalink: /positions/
title: "Graduate Positions"
author_profile: true
---

<style>
  /* Keep headings below the fixed menu bar when a section link is opened */
  .page__content h1, .page__content h2, #minimum-english-scores { scroll-margin-top: 80px; }
  /* Full-width table of contents on this page */
  .sidebar__right { float: none; width: 100%; margin-left: 0; }
  /* Ticks and crosses in the documents table */
  .yes, .no { font-size: 1.3em; font-weight: bold; }
  .yes { color: #2e9e44; }
  .no { color: #d32f2f; }
  /* Indented program sections */
  .program { margin: 1.5em 0 1.5em 1.5em; padding-left: 1em; border-left: 4px solid #52adc8; }
  .program--phd { border-left-color: #e67e22; }
  .program h2 { margin-top: 0; text-align: left; }
  .program > :last-child { margin-bottom: 0; }
  @media (max-width: 600px) {
    .program { margin-left: 0; padding-left: 0.6em; }
    .program th, .program td { padding-left: 0.25em; padding-right: 0.25em; }
  }
  /* Collapsible positions */
  .position { margin: 1em 0; border: 1px solid var(--global-border-color); border-left: 4px solid #52adc8; border-radius: 4px; }
  .position summary { padding: 0.75em 1em; cursor: pointer; text-align: left; }
  .position summary:hover .position__title { text-decoration: underline; }
  .position__title { font-weight: bold; }
  .position__duration { display: block; margin-left: 1.1em; font-size: 0.8em; opacity: 0.8; }
  .position__details { padding: 0.75em 1em; border-top: 1px solid var(--global-border-color); }
  .position__details > :last-child { margin-bottom: 0; }
</style>

{% include toc %}

{% assign adm = site.data.admissions %}

# Open positions

Please contact me at [ekrem.ekici@bogazici.edu.tr](mailto:ekrem.ekici@bogazici.edu.tr) about current opportunities. See [Research](/portfolio/) and [Publications & Talks](/publications/) for our work.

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

I am affiliated with 2 programs for MSc and 1 program for PhD as explained below. Scores and quotas are for the {{ adm.term }} term. Quotas are for the whole program, not for my group.

<div class="program" markdown="1">

## MSc in Computational Science and Engineering (CSE)

This program is for Masters only (see the [program page](https://registration.bogazici.edu.tr/ais/program/225)). It has the following criteria:

| Min. GPA | Min. ALES | or Min. GRE | Quota |
|:-:|:-:|:-:|:-:|
| {{ adm.cse_msc.gpa }} | {{ adm.cse_msc.ales }} | {{ adm.cse_msc.gre }} | {{ adm.cse_msc.quota }} |

On top of these, you should show a **support letter from my side** during your application. So we should agree on a plan about what we are going to do.

</div>

<div class="program" markdown="1">

## MSc in Mechanical Engineering (ME)

This program is a [Mechanical Engineering Masters program](https://registration.bogazici.edu.tr/ais/program/31) with the following criteria:

| Min. GPA | Min. ALES | or Min. GRE | Quota |
|:-:|:-:|:-:|:-:|
| {{ adm.me_msc.gpa }} | {{ adm.me_msc.ales }} | {{ adm.me_msc.gre }} | {{ adm.me_msc.quota }} |

</div>

<div class="program program--phd" markdown="1">

## PhD in Mechanical Engineering (ME)

This is a [Mechanical Engineering PhD program](https://registration.bogazici.edu.tr/ais/program/32) with the minimum criteria below:

| Min. GPA | Min. ALES | or Min. GRE | Quota |
|:-:|:-:|:-:|:-:|
| {{ adm.me_phd.gpa }} | {{ adm.me_phd.ales }} | {{ adm.me_phd.gre }} | {{ adm.me_phd.quota }} |

</div>

# Key dates

These are the dates for the {{ adm.term }} term:

| Step | Date |
|:--|:--|
| Online applications open | {{ adm.opens }} |
| Online applications close | {{ adm.closes }} |
| BUEPT English exam | {{ adm.buept }} |
| Program exams and interviews | {{ adm.exams }} |
| Registration (primary list) | {{ adm.registration }} |

**I recommend double-checking the dates, scores and quotas on the official pages before you apply:**

* [Dates for Mechanical Engineering (MSc and PhD)](https://adaylar.bogazici.edu.tr/en-EN/Page/Admissions/Graduate/Mechanical_Engineering)
* [Dates for Computational Science and Engineering (MSc)](https://adaylar.bogazici.edu.tr/en-EN/Page/Admissions/Graduate/computational_science_and_Engineering)

# How to apply

1. **Email me** at [ekrem.ekici@bogazici.edu.tr](mailto:ekrem.ekici@bogazici.edu.tr) with your CV and transcript, and propose your research project.
2. **Prepare your documents:**

   **Ticked (<span class="yes">✓</span>)** ones are needed for the relevant program application.

   | Document | CSE (MSc) | ME (MSc) | ME (PhD) |
   |:--|:-:|:-:|:-:|
   | Official transcript | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
   | Diploma or expected-graduation letter | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
   | Exam scores ([ALES](https://www.osym.gov.tr/Sayfa/SinavTakvimi) or GRE) | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
   | Proof of English (BUEPT, IELTS, TOEFL or CAE) | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
   | [YDS](https://www.osym.gov.tr/Sayfa/SinavTakvimi), [e-TEP](https://www.osym.gov.tr/SinavGrubu/Index/1) or equivalent score (minimum 55) | <span class="no">✗</span> | <span class="no">✗</span> | <span class="yes">✓</span> |
   | Two reference letters | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
   | Statement of purpose | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
   | Disciplinary record (for degrees from Türkiye only) | <span class="yes">✓</span> | <span class="yes">✓</span> | <span class="yes">✓</span> |
   | Support letter from me | <span class="yes">✓</span> | <span class="no">✗</span> | <span class="no">✗</span> |

   **Minimum English scores** (one of these):
   {: #minimum-english-scores}

   * **BUEPT:** C
   * **TOEFL iBT:** 4.5 overall, and 4.5 in each of Reading, Listening, Speaking and Writing
   * **IELTS Academic:** 6.5 overall, and 6.5 in Academic Writing
   * **CAE:** C

   See the [official list](https://adaylar.bogazici.edu.tr/en-EN/Page/ApplicationDocuments/Graduate) for details and exemptions.
3. **Apply** through the [university's online system](https://registration.bogazici.edu.tr/BUIS/BUISAPPS/GradApplication.aspx).
4. **Attend the program's exam or interview.**

# International Students

**I am still drafting this section, so the information below may change.**
{: style="color: #d32f2f;"}

International students are welcome. You apply through the same online system, within the same dates and with the same minimum criteria. The main differences are:

* **Graduate exam:** you can submit GRE scores instead of ALES. They must be sent directly to Boğaziçi University (GRE code: 3205).
* **Degrees from abroad:** you need a certificate of recognition from the Turkish Council of Higher Education (YÖK). A disciplinary record is not required.
* **English:** for the MSc, you need one exam ticked under "Proof of English" in the table below (see the [minimum scores](#minimum-english-scores)). For the PhD, you need a tick in both columns, from one exam or two. **If you are applying for the PhD, I strongly recommend taking TOEFL iBT or CAE**, because a high enough score can meet both.

  | Exam | Proof of English (MSc and PhD) | YDS 55 or equivalent (PhD only) |
  |:--|:-:|:-:|
  | TOEFL iBT, taken at a test center (Home Edition is not accepted) | <span class="yes">✓</span> | <span class="yes">✓</span> |
  | CAE | <span class="yes">✓</span> | <span class="yes">✓</span> |
  | IELTS Academic | <span class="yes">✓</span> | <span class="no">✗</span> |
  | [BUEPT](https://yadyok.bogazici.edu.tr/en/pages/buept/2440) | <span class="yes">✓</span> | <span class="no">✗</span> |
  | [YDS](https://www.osym.gov.tr/SinavGrubu/Index/7), [e-YDS](https://www.osym.gov.tr/elektronik-yabanci-dil-sinavi-eyds), [YÖKDİL](https://www.osym.gov.tr/SinavGrubu/Index/12) or [e-TEP](https://www.osym.gov.tr/SinavGrubu/Index/1), in a language other than your mother tongue | <span class="no">✗</span> | <span class="yes">✓</span> |

  See the [ÖSYM exam calendar](https://www.osym.gov.tr/Sayfa/SinavTakvimi) for YDS, e-YDS, YÖKDİL and e-TEP dates.

* **Application fee:** USD 10 per program for foreign nationals, excluding bank charges.
* **Tuition fees:** USD 300 per semester for foreign nationals, excluding bank charges. See [Tuition and Fees](https://ogrenciler.bogazici.edu.tr/en/pages/tuition-and-fees/8078) page for further information.
* **After admission:** see the university's pages on [visas](https://intl.bogazici.edu.tr/en/pages/visa/11491) and [residence permits](https://intl.bogazici.edu.tr/en/pages/the-student-residence-permit/11494). You need a residence permit to stay longer than 90 days.

For questions about documents or registration, please contact [globalstudents@bogazici.edu.tr](mailto:globalstudents@bogazici.edu.tr).
