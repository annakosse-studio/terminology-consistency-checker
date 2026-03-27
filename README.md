Terminology Consistency Checker (TCC)



Python CLI tool for validating glossary compliance in bilingual translation datasets.



Overview



Terminology Consistency Checker (TCC) is a lightweight command-line tool designed to support linguistic quality assurance in translation and localization workflows.



The tool analyses bilingual segment data (e.g. translation memory exports or structured CSV tables) and verifies whether approved glossary terms are used consistently in target translations when corresponding source terms are present.



TCC applies rule-based matching and highlights segments where expected terminology is missing, enabling targeted review by translators and localization specialists.



Key features

CSV-based input for translations and glossary

automatic detection of missing approved terminology

case-insensitive matching with word-boundary awareness

human-readable text report

structured CSV export for QA workflows

Quick Start

Input files



translations.csv



source,target

Open Settings,Откройте параметры

Cancel,Отменить



glossary.csv



source\_term,target\_term

settings,настройки

cancel,отмена

Run the tool

python cli.py --translations data/translations.csv --glossary data/glossary.csv

Output



The tool generates:



report.txt — human-readable QA summary

findings.csv — structured list of issues



Example finding:



Source: Open Settings

Target: Откройте параметры

Expected: настройки

Example workflow



After completing a translation project, the translator exports a bilingual table and runs TCC as a pre-delivery QA step.



The tool highlights segments where approved terminology is not used, allowing targeted corrections and improving consistency across large or repetitive localization datasets.



Limitations

uses simple rule-based matching (substring + word boundaries)

does not account for grammatical variation or inflection

may flag linguistically valid forms (e.g. "сохраните" vs "сохранить")

does not support multiple approved variants per term (yet)



The tool is intended as a QA aid, not an automatic correction system.



Roadmap



Planned improvements:



morphology-aware matching (handling inflected forms)

support for multiple target variants per glossary term

configurable matching strictness

improved reporting and filtering options

potential support for additional input formats

Project goals



This project demonstrates practical applications of Python in:



translation quality assurance

terminology management

localization engineering workflows

rule-based linguistic data analysis

Positioning



This tool is part of a portfolio focused on building practical QA utilities for translation and localization workflows, combining linguistic expertise with Python-based automation.

