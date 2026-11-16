#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": r[3] if len(r) > 3 and r[3] else "none",
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = '2026-11-16'
ACTIVE_SINCE = '2026-10-17'

C = [
    (
        'ABAP tooling',
        None,
        [
            (
                'ABAP Cleaner',
                'SAP/abap-cleaner',
                "Configurable tool that applies 100+ cleanup rules to ABAP code in one keystroke, automating as much of a clean-ABAP style as it can while leaving the rule set under the user's control.",
            ),
            (
                'ABAP File Formats',
                'SAP/abap-file-formats',
                'File format definitions for storing ABAP repository objects as files, intended for tools such as ADT, gCTS and abapGit. The project is still early, and the README does not recommend productive use yet.',
            ),
            (
                'ABAP OpenAPI',
                'abap-openapi/abap-openapi',
                'OpenAPI generator, written in ABAP, that creates API clients, ICF server handlers and implementation stubs from OpenAPI documents.',
            ),
            (
                'ABAP to JS transpiler',
                'abaplint/transpiler',
                'Transpiler and runtime that compile ABAP, expected in 7.02 syntax, to ES6 JavaScript. GitHub reports no licence file, so read the repository before you use it.',
            ),
            (
                'abapGit',
                'abapGit/abapGit',
                'Git client for ABAP that works with GitHub, GitLab, Bitbucket, Azure DevOps and other Git hosts, on ABAP 702 SP 8 or higher.',
            ),
            (
                'abaplint',
                'abaplint/abaplint',
                'Standalone linter and static analysis for ABAP, expecting code serialised with abapGit.',
            ),
            (
                'abaplint for VS Code',
                'abaplint/vscode-abaplint',
                'Visual Studio Code extension for abaplint.',
            ),
            (
                'Code Pal for ABAP',
                'SAP/code-pal-for-abap',
                'Configurable Code Inspector and ATC checks that help a project follow the Clean ABAP style guide. This is the legacy edition for local checks from SAP_BASIS 7.40; a Cloud Edition lives in a separate repository.',
            ),
            (
                'SAP Code Style Guides',
                'SAP/styleguides',
                'SAP style guides for coding, including Clean ABAP and ABAP code reviews. GitHub reports no standard SPDX licence; a CC BY 3.0 licence file is in the tree.',
            ),
        ],
    ),
    (
        'CAP plugins and samples',
        None,
        [
            (
                'CAP Attachments',
                'cap-js/attachments',
                'CDS plugin that adds out-of-the-box attachment storage and handling through an Attachments aspect, including integration with the SAP Object Store.',
            ),
            (
                'CAP Change Tracking',
                'cap-js/change-tracking',
                'CDS plugin that captures, stores and displays change records for modelled entities.',
            ),
            (
                'CAP GraphQL',
                'cap-js/graphql',
                'CDS protocol adapter that exposes CAP services as a GraphQL API.',
            ),
            (
                'CAP MCP Server',
                'cap-js/mcp-server',
                'Model Context Protocol server for AI-assisted development of CAP applications.',
            ),
            (
                'CAP SQL Database Services',
                'cap-js/cds-dbs',
                'Monorepo of SQL database services for CAP.',
            ),
            (
                'CDS Typer',
                'cap-js/cds-typer',
                'Type generator that produces JavaScript or TypeScript types from CDS models.',
            ),
            (
                'OData V2 adapter',
                'cap-js-community/odata-v2-adapter',
                'Community CDS plugin that exposes a full OData V2 service in front of a CAP application.',
            ),
        ],
    ),
    (
        'OpenUI5, Fiori and UI tools',
        None,
        [
            (
                'Fundamental Library for Angular',
                'SAP/fundamental-ngx',
                'Angular component library for the SAP Design System, known as Fundamental Library for Angular.',
            ),
            (
                'Fundamental Styles',
                'SAP/fundamental-styles',
                'SAP Design System component library of styles for building SAP user interfaces.',
            ),
            (
                'Luigi',
                'luigi-project/luigi',
                'Micro frontend framework for breaking a web application into feature-based, independently deployable micro frontends. The repository now lives at luigi-project/luigi.',
            ),
            (
                'Open UX Tools',
                'SAP/open-ux-tools',
                'Monorepo of libraries and tools that support SAP Fiori and Open UX application development, including generators and UI5-related utilities.',
            ),
            (
                'OpenUI5',
                'UI5/openui5',
                'JavaScript UI library for building enterprise web applications that run in the browser, with a control set and data binding to JSON, XML and OData models. Licensed under Apache 2.0.',
            ),
            (
                'OpenUI5 Sample App',
                'UI5/sample-app',
                'Sample OpenUI5 application used to demonstrate the UI5 CLI and a typical application layout. The repository now lives at UI5/sample-app.',
            ),
            (
                'UI5 CLI',
                'UI5/cli',
                'Open, modular toolchain for developing, building and packaging OpenUI5 and SAPUI5 applications, components and libraries.',
            ),
            (
                'UI5 Ecosystem Showcase',
                'ui5-community/ui5-ecosystem-showcase',
                'Showcase repository for UI5 tooling extensibility, combining open-source community tasks, middlewares and tooling extensions.',
            ),
            (
                'UI5 linter',
                'UI5/linter',
                'Static code analysis tool for UI5.',
            ),
            (
                'UI5 TypeScript',
                'UI5/typescript',
                'Tooling that enables TypeScript support in OpenUI5 and SAPUI5 projects. The repository now lives at UI5/typescript.',
            ),
            (
                'UI5 Web Components',
                'UI5/webcomponents',
                'Enterprise-oriented HTML web components built on native browser APIs. The repository now lives at UI5/webcomponents.',
            ),
            (
                'UI5 Web Components for React',
                'UI5/webcomponents-react',
                'React wrappers for UI5 Web Components. The repository now lives at UI5/webcomponents-react.',
            ),
        ],
    ),
    (
        'BTP SDKs and Cloud SDK',
        None,
        [
            (
                'Cloud MTA Build Tool',
                'SAP/cloud-mta-build-tool',
                'Command-line tool that builds Multi-Target Applications (MTA) for cloud applications.',
            ),
            (
                'SAP AI SDK for Java',
                'SAP/ai-sdk-java',
                'Official SAP Cloud SDK for AI in Java, for integrating chat completion and related AI services into applications.',
            ),
            (
                'SAP AI SDK for JavaScript',
                'SAP/ai-sdk-js',
                'Official SAP Cloud SDK for AI in JavaScript and TypeScript.',
            ),
            (
                'SAP Cloud SDK for iOS Fiori',
                'SAP/cloud-sdk-ios-fiori',
                'SwiftUI implementation of the SAP Fiori for iOS design language.',
            ),
            (
                'SAP Cloud SDK for Java',
                'SAP/cloud-sdk-java',
                'Java SDK for building applications on SAP Business Technology Platform that communicate with SAP solutions such as SAP S/4HANA Cloud and SAP SuccessFactors. Licensed under Apache 2.0.',
            ),
            (
                'SAP Cloud SDK for JavaScript',
                'SAP/cloud-sdk-js',
                'JavaScript and TypeScript SDK for building side-by-side extension applications on SAP Business Technology Platform that integrate with SAP solutions such as SAP S/4HANA and SAP SuccessFactors. The repository is Apache 2.0, and the README states that some dependencies use the SAP Developer License, which limits those dependencies to development use.',
            ),
            (
                'SAP Cloud SDK for Python',
                'SAP/cloud-sdk-python',
                'Official Python client for SAP BTP services, with modular interfaces for authentication, secrets, destinations and other foundation services.',
            ),
            (
                'SAP Cloud Security XSUAA integration',
                'SAP/cloud-security-xsuaa-integration',
                'Integration libraries and samples for authenticating users and clients with SAP Cloud Security and XSUAA.',
            ),
            (
                'Terraform Provider for BTP',
                'SAP/terraform-provider-btp',
                'Terraform provider for SAP Business Technology Platform.',
            ),
        ],
    ),
    (
        'Connectors and integration',
        None,
        [
            (
                'ABAP SDK for Azure',
                'Microsoft/ABAP-SDK-for-Azure',
                'ABAP libraries for native integration of SAP systems with Azure services.',
            ),
            (
                'node-rfc',
                'SAP-archive/node-rfc',
                'Asynchronous, non-blocking SAP NetWeaver RFC SDK bindings for Node.js. The repository is archived and now lives at SAP-archive/node-rfc. This snapshot last saw a push on 2024-12-13.',
            ),
            (
                'OData Vocabularies',
                'SAP/odata-vocabularies',
                'SAP vocabularies for semantic markup of structured data published through OData.',
            ),
            (
                'PyRFC',
                'SAP-archive/PyRFC',
                'Asynchronous, non-blocking SAP NetWeaver RFC SDK bindings for Python. The repository is archived and now lives at SAP-archive/PyRFC. This snapshot last saw a push on 2025-03-12.',
            ),
        ],
    ),
    (
        'Testing',
        None,
        [
            (
                'wdi5',
                'ui5-community/wdi5',
                'End-to-end test framework for UI5 web applications, built on WebdriverIO and UI5.',
            ),
        ],
    ),
    (
        'CI and CD',
        None,
        [
            (
                'Project Piper',
                'SAP/jenkins-library',
                'Jenkins shared library, known as Project Piper, with steps and pipelines for continuous delivery in SAP landscapes.',
            ),
        ],
    ),
    (
        'Samples and community',
        None,
        [
            (
                'ABAP Cheat Sheets',
                'SAP-samples/abap-cheat-sheets',
                'Executable demo examples that present ABAP syntax in a nutshell.',
            ),
            (
                'Capire docs',
                'capire/docs',
                'Source of the official Capire documentation for the SAP Cloud Application Programming Model.',
            ),
            (
                'Capire samples',
                'capire/samples',
                'Monorepo of official CAP sample projects.',
            ),
            (
                'dotABAP list',
                'dotabap/dotabap-list',
                'Machine-readable list of ABAP open-source projects shown on dotabap.org.',
            ),
            (
                'Fiori elements feature showcase',
                'SAP-samples/fiori-elements-feature-showcase',
                'Sample application that demonstrates a broad set of SAP Fiori elements for OData V4 features, with a focus on the list report and object page.',
            ),
            (
                'SFlight',
                'SAP-samples/cap-sflight',
                'Reference flight-booking application built with the SAP Cloud Application Programming Model and SAP Fiori elements.',
            ),
            (
                'Spartacus',
                'SAP/spartacus',
                'Lean, Angular-based JavaScript storefront for SAP Commerce Cloud.',
            ),
        ],
    ),
]

INTRO = {'ABAP tooling': 'Git clients, linters, cleaners, style guides and file-format work for ABAP development.\n', 'CAP plugins and samples': 'Open-source CAP plugins and type tools whose repositories use an OSI licence, mostly Apache 2.0. The core CAP runtimes are published under the SAP Developer License 3.2 CAP and are not listed here. Official sample applications appear under Samples and community.\n', 'OpenUI5, Fiori and UI tools': 'The OpenUI5 library, the UI5 CLI and linter, web components, Fiori and Open UX tooling, and related UI kits. Some repositories have moved from the SAP organisation to UI5 or luigi-project; the links below use the current canonical URL.\n', 'BTP SDKs and Cloud SDK': 'Official SDKs and providers for SAP Business Technology Platform, including the SAP Cloud SDK, Cloud Security libraries, the MTA build tool and the Terraform provider. The JavaScript Cloud SDK is Apache 2.0, and its README notes that some dependencies use the SAP Developer License.\n', 'Connectors and integration': 'Libraries for calling SAP systems over RFC, OData vocabularies, and an ABAP SDK for Azure. The NetWeaver RFC bindings for Python and Node.js have been archived.\n', 'Testing': 'End-to-end testing tools for UI5 applications.\n', 'CI and CD': 'Pipeline libraries for continuous delivery in SAP landscapes.\n', 'Samples and community': 'Official samples, documentation sources, a community catalogue of ABAP open-source projects, and the Spartacus Commerce storefront.\n'}

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

RELATED = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# Awesome Craft SAP [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.

<img src="assets/craft-sap.svg" alt="Pixel-art workshop with linked system cabinets, a code terminal and a tile board on a workbench, labelled CRAFT SAP" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-SAP?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-SAP/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-SAP?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-SAP/commits/main)

</div>

Open-source tools can now cover a large part of an SAP development workflow: ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP and Cloud SDKs, connectors, testing, CI/CD and community samples. Every GitHub entry below was checked on {AS}. Check each project's licence before you connect it to an SAP system. The core CAP runtimes are published under the SAP Developer License 3.2 CAP and are not listed here; the CAP entries below are components whose repositories use an OSI licence.

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + "Read each project licence before you use it with an SAP system, and note that some SAP repositories or their dependencies use the SAP Developer License rather than an OSI licence.\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    "[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-SAP&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-SAP&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
