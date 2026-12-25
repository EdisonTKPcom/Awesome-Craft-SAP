<div align="center">

# Awesome Craft SAP [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.

<img src="assets/craft-sap.svg" alt="Pixel-art workshop with linked system cabinets, a code terminal and a tile board on a workbench, labelled CRAFT SAP" width="100%">

![Tools](https://img.shields.io/badge/tools-50-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-21.6k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-SAP?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-SAP/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-SAP?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-SAP/commits/main)

</div>

Open-source tools can now cover a large part of an SAP development workflow: ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP and Cloud SDKs, connectors, testing, CI/CD and community samples. Every GitHub entry below was checked on 2026-11-16. Check each project's licence before you connect it to an SAP system. The core CAP runtimes are published under the SAP Developer License 3.2 CAP and are not listed here; the CAP entries below are components whose repositories use an OSI licence.

## Contents

- [Dashboard](#dashboard)
- [ABAP tooling](#abap-tooling)
- [CAP plugins and samples](#cap-plugins-and-samples)
- [OpenUI5, Fiori and UI tools](#openui5-fiori-and-ui-tools)
- [BTP SDKs and Cloud SDK](#btp-sdks-and-cloud-sdk)
- [Connectors and integration](#connectors-and-integration)
- [Testing](#testing)
- [CI and CD](#ci-and-cd)
- [Samples and community](#samples-and-community)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">50</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">21.6k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">7.5k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">42/50</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">12</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-16. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-16. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-16. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">21.6k</span>) and combined forks (<span class="ev-est">7.5k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (50 of 50 entries for stars, 50 of 50 for forks).
- Pushed in the last 30 days (<span class="ev-est">42/50</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-17. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>OpenUI5</b></td><td>OpenUI5, Fiori and UI tools</td><td align="right"><span class="ev-fact">3.3k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>SAP Code Style Guides</b></td><td>ABAP tooling</td><td align="right"><span class="ev-fact">2.0k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>abapGit</b></td><td>ABAP tooling</td><td align="right"><span class="ev-fact">2.0k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">4</td><td><b>ABAP Cheat Sheets</b></td><td>Samples and community</td><td align="right"><span class="ev-fact">1.8k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">5</td><td><b>UI5 Web Components</b></td><td>OpenUI5, Fiori and UI tools</td><td align="right"><span class="ev-fact">1.8k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">6</td><td><b>Luigi</b></td><td>OpenUI5, Fiori and UI tools</td><td align="right"><span class="ev-fact">928</span></td><td><code>██████</code></td></tr>
<tr><td align="center">7</td><td><b>Project Piper</b></td><td>CI and CD</td><td align="right"><span class="ev-fact">824</span></td><td><code>█████</code></td></tr>
<tr><td align="center">8</td><td><b>Spartacus</b></td><td>Samples and community</td><td align="right"><span class="ev-fact">786</span></td><td><code>█████</code></td></tr>
<tr><td align="center">9</td><td><b>ABAP Cleaner</b></td><td>ABAP tooling</td><td align="right"><span class="ev-fact">682</span></td><td><code>████</code></td></tr>
<tr><td align="center">10</td><td><b>PyRFC</b></td><td>Connectors and integration</td><td align="right"><span class="ev-fact">577</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "ABAP tooling" : 5851
    "CAP plugins and samples" : 364
    "OpenUI5, Fiori and UI tools" : 8661
    "BTP SDKs and Cloud SDK" : 1059
    "Connectors and integration" : 1242
    "Testing" : 123
    "CI and CD" : 824
    "Samples and community" : 3441
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-41-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-7-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-1-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with an SAP system, and note that some SAP repositories or their dependencies use the SAP Developer License rather than an OSI licence.

## ABAP tooling

Git clients, linters, cleaners, style guides and file-format work for ABAP development.

- [ABAP Cleaner](https://github.com/SAP/abap-cleaner) - Configurable tool that applies 100+ cleanup rules to ABAP code in one keystroke, automating as much of a clean-ABAP style as it can while leaving the rule set under the user's control. ![Stars](https://img.shields.io/github/stars/SAP/abap-cleaner?style=flat-square&label=%E2%AD%90)
- [ABAP File Formats](https://github.com/SAP/abap-file-formats) - File format definitions for storing ABAP repository objects as files, intended for tools such as ADT, gCTS and abapGit. The project is still early, and the README does not recommend productive use yet. ![Stars](https://img.shields.io/github/stars/SAP/abap-file-formats?style=flat-square&label=%E2%AD%90)
- [ABAP OpenAPI](https://github.com/abap-openapi/abap-openapi) - OpenAPI generator, written in ABAP, that creates API clients, ICF server handlers and implementation stubs from OpenAPI documents. ![Stars](https://img.shields.io/github/stars/abap-openapi/abap-openapi?style=flat-square&label=%E2%AD%90)
- [ABAP to JS transpiler](https://github.com/abaplint/transpiler) - Transpiler and runtime that compile ABAP, expected in 7.02 syntax, to ES6 JavaScript. GitHub reports no licence file, so read the repository before you use it. ![Stars](https://img.shields.io/github/stars/abaplint/transpiler?style=flat-square&label=%E2%AD%90)
- [abapGit](https://github.com/abapGit/abapGit) - Git client for ABAP that works with GitHub, GitLab, Bitbucket, Azure DevOps and other Git hosts, on ABAP 702 SP 8 or higher. ![Stars](https://img.shields.io/github/stars/abapGit/abapGit?style=flat-square&label=%E2%AD%90)
- [SAP S/4HANA Clean Core Check](https://github.com/enwecklerpro/sap-clean-core-action) - MIT-licensed GitHub Action that scans ABAP / abapGit repositories against the official SAP Cloudification Repository for Clean Core scores, Cloud successors, and unverifiable dynamic calls. ![Stars](https://img.shields.io/github/stars/enwecklerpro/sap-clean-core-action?style=flat-square&label=%E2%AD%90)
- [abaplint](https://github.com/abaplint/abaplint) - Standalone linter and static analysis for ABAP, expecting code serialised with abapGit. ![Stars](https://img.shields.io/github/stars/abaplint/abaplint?style=flat-square&label=%E2%AD%90)
- [abaplint for VS Code](https://github.com/abaplint/vscode-abaplint) - Visual Studio Code extension for abaplint. ![Stars](https://img.shields.io/github/stars/abaplint/vscode-abaplint?style=flat-square&label=%E2%AD%90)
- [Code Pal for ABAP](https://github.com/SAP/code-pal-for-abap) - Configurable Code Inspector and ATC checks that help a project follow the Clean ABAP style guide. This is the legacy edition for local checks from SAP_BASIS 7.40; a Cloud Edition lives in a separate repository. ![Stars](https://img.shields.io/github/stars/SAP/code-pal-for-abap?style=flat-square&label=%E2%AD%90)
- [SAP Code Style Guides](https://github.com/SAP/styleguides) - SAP style guides for coding, including Clean ABAP and ABAP code reviews. GitHub reports no standard SPDX licence; a CC BY 3.0 licence file is in the tree. ![Stars](https://img.shields.io/github/stars/SAP/styleguides?style=flat-square&label=%E2%AD%90)

## CAP plugins and samples

Open-source CAP plugins and type tools whose repositories use an OSI licence, mostly Apache 2.0. The core CAP runtimes are published under the SAP Developer License 3.2 CAP and are not listed here. Official sample applications appear under Samples and community.

- [CAP Attachments](https://github.com/cap-js/attachments) - CDS plugin that adds out-of-the-box attachment storage and handling through an Attachments aspect, including integration with the SAP Object Store. ![Stars](https://img.shields.io/github/stars/cap-js/attachments?style=flat-square&label=%E2%AD%90)
- [CAP Change Tracking](https://github.com/cap-js/change-tracking) - CDS plugin that captures, stores and displays change records for modelled entities. ![Stars](https://img.shields.io/github/stars/cap-js/change-tracking?style=flat-square&label=%E2%AD%90)
- [CAP GraphQL](https://github.com/cap-js/graphql) - CDS protocol adapter that exposes CAP services as a GraphQL API. ![Stars](https://img.shields.io/github/stars/cap-js/graphql?style=flat-square&label=%E2%AD%90)
- [CAP MCP Server](https://github.com/cap-js/mcp-server) - Model Context Protocol server for AI-assisted development of CAP applications. ![Stars](https://img.shields.io/github/stars/cap-js/mcp-server?style=flat-square&label=%E2%AD%90)
- [CAP SQL Database Services](https://github.com/cap-js/cds-dbs) - Monorepo of SQL database services for CAP. ![Stars](https://img.shields.io/github/stars/cap-js/cds-dbs?style=flat-square&label=%E2%AD%90)
- [CDS Typer](https://github.com/cap-js/cds-typer) - Type generator that produces JavaScript or TypeScript types from CDS models. ![Stars](https://img.shields.io/github/stars/cap-js/cds-typer?style=flat-square&label=%E2%AD%90)
- [OData V2 adapter](https://github.com/cap-js-community/odata-v2-adapter) - Community CDS plugin that exposes a full OData V2 service in front of a CAP application. ![Stars](https://img.shields.io/github/stars/cap-js-community/odata-v2-adapter?style=flat-square&label=%E2%AD%90)

## OpenUI5, Fiori and UI tools

The OpenUI5 library, the UI5 CLI and linter, web components, Fiori and Open UX tooling, and related UI kits. Some repositories have moved from the SAP organisation to UI5 or luigi-project; the links below use the current canonical URL.

- [Fundamental Library for Angular](https://github.com/SAP/fundamental-ngx) - Angular component library for the SAP Design System, known as Fundamental Library for Angular. ![Stars](https://img.shields.io/github/stars/SAP/fundamental-ngx?style=flat-square&label=%E2%AD%90)
- [Fundamental Styles](https://github.com/SAP/fundamental-styles) - SAP Design System component library of styles for building SAP user interfaces. ![Stars](https://img.shields.io/github/stars/SAP/fundamental-styles?style=flat-square&label=%E2%AD%90)
- [Luigi](https://github.com/luigi-project/luigi) - Micro frontend framework for breaking a web application into feature-based, independently deployable micro frontends. The repository now lives at luigi-project/luigi. ![Stars](https://img.shields.io/github/stars/luigi-project/luigi?style=flat-square&label=%E2%AD%90)
- [Open UX Tools](https://github.com/SAP/open-ux-tools) - Monorepo of libraries and tools that support SAP Fiori and Open UX application development, including generators and UI5-related utilities. ![Stars](https://img.shields.io/github/stars/SAP/open-ux-tools?style=flat-square&label=%E2%AD%90)
- [OpenUI5](https://github.com/UI5/openui5) - JavaScript UI library for building enterprise web applications that run in the browser, with a control set and data binding to JSON, XML and OData models. Licensed under Apache 2.0. ![Stars](https://img.shields.io/github/stars/UI5/openui5?style=flat-square&label=%E2%AD%90)
- [OpenUI5 Sample App](https://github.com/UI5/sample-app) - Sample OpenUI5 application used to demonstrate the UI5 CLI and a typical application layout. The repository now lives at UI5/sample-app. ![Stars](https://img.shields.io/github/stars/UI5/sample-app?style=flat-square&label=%E2%AD%90)
- [UI5 CLI](https://github.com/UI5/cli) - Open, modular toolchain for developing, building and packaging OpenUI5 and SAPUI5 applications, components and libraries. ![Stars](https://img.shields.io/github/stars/UI5/cli?style=flat-square&label=%E2%AD%90)
- [UI5 Ecosystem Showcase](https://github.com/ui5-community/ui5-ecosystem-showcase) - Showcase repository for UI5 tooling extensibility, combining open-source community tasks, middlewares and tooling extensions. ![Stars](https://img.shields.io/github/stars/ui5-community/ui5-ecosystem-showcase?style=flat-square&label=%E2%AD%90)
- [UI5 linter](https://github.com/UI5/linter) - Static code analysis tool for UI5. ![Stars](https://img.shields.io/github/stars/UI5/linter?style=flat-square&label=%E2%AD%90)
- [UI5 TypeScript](https://github.com/UI5/typescript) - Tooling that enables TypeScript support in OpenUI5 and SAPUI5 projects. The repository now lives at UI5/typescript. ![Stars](https://img.shields.io/github/stars/UI5/typescript?style=flat-square&label=%E2%AD%90)
- [UI5 Web Components](https://github.com/UI5/webcomponents) - Enterprise-oriented HTML web components built on native browser APIs. The repository now lives at UI5/webcomponents. ![Stars](https://img.shields.io/github/stars/UI5/webcomponents?style=flat-square&label=%E2%AD%90)
- [UI5 Web Components for React](https://github.com/UI5/webcomponents-react) - React wrappers for UI5 Web Components. The repository now lives at UI5/webcomponents-react. ![Stars](https://img.shields.io/github/stars/UI5/webcomponents-react?style=flat-square&label=%E2%AD%90)

## BTP SDKs and Cloud SDK

Official SDKs and providers for SAP Business Technology Platform, including the SAP Cloud SDK, Cloud Security libraries, the MTA build tool and the Terraform provider. The JavaScript Cloud SDK is Apache 2.0, and its README notes that some dependencies use the SAP Developer License.

- [Cloud MTA Build Tool](https://github.com/SAP/cloud-mta-build-tool) - Command-line tool that builds Multi-Target Applications (MTA) for cloud applications. ![Stars](https://img.shields.io/github/stars/SAP/cloud-mta-build-tool?style=flat-square&label=%E2%AD%90)
- [SAP AI SDK for Java](https://github.com/SAP/ai-sdk-java) - Official SAP Cloud SDK for AI in Java, for integrating chat completion and related AI services into applications. ![Stars](https://img.shields.io/github/stars/SAP/ai-sdk-java?style=flat-square&label=%E2%AD%90)
- [SAP AI SDK for JavaScript](https://github.com/SAP/ai-sdk-js) - Official SAP Cloud SDK for AI in JavaScript and TypeScript. ![Stars](https://img.shields.io/github/stars/SAP/ai-sdk-js?style=flat-square&label=%E2%AD%90)
- [SAP Cloud SDK for iOS Fiori](https://github.com/SAP/cloud-sdk-ios-fiori) - SwiftUI implementation of the SAP Fiori for iOS design language. ![Stars](https://img.shields.io/github/stars/SAP/cloud-sdk-ios-fiori?style=flat-square&label=%E2%AD%90)
- [SAP Cloud SDK for Java](https://github.com/SAP/cloud-sdk-java) - Java SDK for building applications on SAP Business Technology Platform that communicate with SAP solutions such as SAP S/4HANA Cloud and SAP SuccessFactors. Licensed under Apache 2.0. ![Stars](https://img.shields.io/github/stars/SAP/cloud-sdk-java?style=flat-square&label=%E2%AD%90)
- [SAP Cloud SDK for JavaScript](https://github.com/SAP/cloud-sdk-js) - JavaScript and TypeScript SDK for building side-by-side extension applications on SAP Business Technology Platform that integrate with SAP solutions such as SAP S/4HANA and SAP SuccessFactors. The repository is Apache 2.0, and the README states that some dependencies use the SAP Developer License, which limits those dependencies to development use. ![Stars](https://img.shields.io/github/stars/SAP/cloud-sdk-js?style=flat-square&label=%E2%AD%90)
- [SAP Cloud SDK for Python](https://github.com/SAP/cloud-sdk-python) - Official Python client for SAP BTP services, with modular interfaces for authentication, secrets, destinations and other foundation services. ![Stars](https://img.shields.io/github/stars/SAP/cloud-sdk-python?style=flat-square&label=%E2%AD%90)
- [SAP Cloud Security XSUAA integration](https://github.com/SAP/cloud-security-services-integration-library) - Integration libraries and samples for authenticating users and clients with SAP Cloud Security and XSUAA. ![Stars](https://img.shields.io/github/stars/SAP/cloud-security-services-integration-library?style=flat-square&label=%E2%AD%90)
- [Terraform Provider for BTP](https://github.com/SAP/terraform-provider-btp) - Terraform provider for SAP Business Technology Platform. ![Stars](https://img.shields.io/github/stars/SAP/terraform-provider-btp?style=flat-square&label=%E2%AD%90)

## Connectors and integration

Libraries for calling SAP systems over RFC, OData vocabularies, and an ABAP SDK for Azure. The NetWeaver RFC bindings for Python and Node.js have been archived.

- [ABAP SDK for Azure](https://github.com/Microsoft/ABAP-SDK-for-Azure) - ABAP libraries for native integration of SAP systems with Azure services. ![Stars](https://img.shields.io/github/stars/Microsoft/ABAP-SDK-for-Azure?style=flat-square&label=%E2%AD%90)
- [node-rfc](https://github.com/SAP-archive/node-rfc) - Asynchronous, non-blocking SAP NetWeaver RFC SDK bindings for Node.js. The repository is archived and now lives at SAP-archive/node-rfc. This snapshot last saw a push on 2024-12-13. ![Stars](https://img.shields.io/github/stars/SAP-archive/node-rfc?style=flat-square&label=%E2%AD%90)
- [OData Vocabularies](https://github.com/SAP/odata-vocabularies) - SAP vocabularies for semantic markup of structured data published through OData. ![Stars](https://img.shields.io/github/stars/SAP/odata-vocabularies?style=flat-square&label=%E2%AD%90)
- [PyRFC](https://github.com/SAP-archive/PyRFC) - Asynchronous, non-blocking SAP NetWeaver RFC SDK bindings for Python. The repository is archived and now lives at SAP-archive/PyRFC. This snapshot last saw a push on 2025-03-12. ![Stars](https://img.shields.io/github/stars/SAP-archive/PyRFC?style=flat-square&label=%E2%AD%90)

## Testing

End-to-end testing tools for UI5 applications.

- [wdi5](https://github.com/ui5-community/wdi5) - End-to-end test framework for UI5 web applications, built on WebdriverIO and UI5. ![Stars](https://img.shields.io/github/stars/ui5-community/wdi5?style=flat-square&label=%E2%AD%90)

## CI and CD

Pipeline libraries for continuous delivery in SAP landscapes.

- [Project Piper](https://github.com/SAP/jenkins-library) - Jenkins shared library, known as Project Piper, with steps and pipelines for continuous delivery in SAP landscapes. ![Stars](https://img.shields.io/github/stars/SAP/jenkins-library?style=flat-square&label=%E2%AD%90)

## Samples and community

Official samples, documentation sources, a community catalogue of ABAP open-source projects, and the Spartacus Commerce storefront.

- [ABAP Cheat Sheets](https://github.com/SAP-samples/abap-cheat-sheets) - Executable demo examples that present ABAP syntax in a nutshell. ![Stars](https://img.shields.io/github/stars/SAP-samples/abap-cheat-sheets?style=flat-square&label=%E2%AD%90)
- [Capire docs](https://github.com/capire/docs) - Source of the official Capire documentation for the SAP Cloud Application Programming Model. ![Stars](https://img.shields.io/github/stars/capire/docs?style=flat-square&label=%E2%AD%90)
- [Capire samples](https://github.com/capire/samples) - Monorepo of official CAP sample projects. ![Stars](https://img.shields.io/github/stars/capire/samples?style=flat-square&label=%E2%AD%90)
- [dotABAP list](https://github.com/dotabap/dotabap-list) - Machine-readable list of ABAP open-source projects shown on dotabap.org. ![Stars](https://img.shields.io/github/stars/dotabap/dotabap-list?style=flat-square&label=%E2%AD%90)
- [Fiori elements feature showcase](https://github.com/SAP-samples/fiori-elements-feature-showcase) - Sample application that demonstrates a broad set of SAP Fiori elements for OData V4 features, with a focus on the list report and object page. ![Stars](https://img.shields.io/github/stars/SAP-samples/fiori-elements-feature-showcase?style=flat-square&label=%E2%AD%90)
- [SFlight](https://github.com/SAP-samples/cap-sflight) - Reference flight-booking application built with the SAP Cloud Application Programming Model and SAP Fiori elements. ![Stars](https://img.shields.io/github/stars/SAP-samples/cap-sflight?style=flat-square&label=%E2%AD%90)
- [Spartacus](https://github.com/SAP/spartacus) - Lean, Angular-based JavaScript storefront for SAP Commerce Cloud. ![Stars](https://img.shields.io/github/stars/SAP/spartacus?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-SAP&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-SAP&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
