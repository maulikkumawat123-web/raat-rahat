# Raat Rahat

**Raat Rahat** is a simple web app that helps volunteers get blankets and warm clothes to people sleeping outside on cold winter nights.

Built by team **Hello World** for the AWS Winter Hacks (17–20 December 2026).

**Live app:** https://raat-rahat.amplify.app/

## The problem

Every winter, someone walking past a person shivering on the footpath wants to help, but has no idea who to tell. At the same time, volunteers and small groups have spare blankets but don't know where they are needed tonight. When they do find out, two groups sometimes reach the same spot while another place gets nobody.

## What Raat Rahat does

1. **Report:** anyone can report a case in under a minute: where, how many people, and what is needed (blanket, warm clothes, or blanket and food).
2. **Alert:** volunteers get an email straight away.
3. **Claim:** a volunteer taps **I am going**. The case is locked, so a second volunteer cannot claim the same case.
4. **Deliver:** after the delivery, the volunteer taps **Mark delivered** and the case is closed.

The claim lock is the part we cared about most. It is done with a conditional write in DynamoDB, so even if two people tap at the same moment, only one of them succeeds.

## How it works on AWS

| Part | AWS service |
|---|---|
| Website hosting | AWS Amplify |
| Public API | Amazon API Gateway (HTTP API) |
| Backend logic | AWS Lambda (Python) |
| Data | Amazon DynamoDB |
| Volunteer email alerts | Amazon SNS |

```
Browser  ->  API Gateway  ->  Lambda  ->  DynamoDB
                                 |
                                 +----->  SNS  ->  volunteer email
```

## Project structure

```
raat-rahat/
├── index.html        page with the report form and the case list
├── style.css         styling
├── js/
│   ├── config.js     API URL
│   ├── api.js        calls to the backend
│   ├── ui.js         draws the case cards
│   └── app.js        connects everything
├── backend/
│   ├── lambda_function.py   routes the requests
│   ├── database.py          DynamoDB reads and writes
│   ├── validation.py        checks and builds a new case
│   ├── notify.py            sends the SNS alert
│   └── responses.py         common reply format
├── package.json, build.js, amplify.jsonc   Amplify build setup
└── README.md
```

The code is split into small modules so each file does one job and is easy to reuse or change.

## API routes

| Method | Route | What it does |
|---|---|---|
| GET | `/cases` | list all cases |
| POST | `/cases` | create a new case and send the alert |
| POST | `/cases/{id}/claim` | claim an open case |
| POST | `/cases/{id}/done` | mark a claimed case as delivered |

## Safety and privacy choices

- No photos of people and no personal contact details are collected, only a location and a need.
- The page reminds users to call **112** first if someone is unconscious or seriously unwell.
- All text is shown on the page as plain text, never as HTML.

## Limitations and next steps

This is a hackathon build, so some things are kept simple on purpose:

- Anyone can report and claim. A real version needs volunteer sign-in and verification.
- Cases are entered as typed text. Map pins and the live night temperature (to mark very cold nights as urgent) are the next things we would add.
- Alerts go to one email list. SMS or WhatsApp would reach volunteers faster.

## AI tools used

Claude (Anthropic) helped us plan the idea, write the code and set up the AWS services. We tested the app ourselves end to end.

## Team

Hello World