// Every project on the site. The order here is the order on the home page.
// Figures come from the CV or the project's repository. When the code is public, keep the source link next to the number.
import type { ImageMetadata } from 'astro';
import lifeosCover from '../assets/projects/lifeos-cover.png';
import lifeosWeek from '../assets/projects/lifeos-week.png';
import lifeosGoals from '../assets/projects/lifeos-goals.png';
import vatRecords from '../assets/projects/vatmatch-records.png';
import vatRecord from '../assets/projects/vatmatch-record.png';
import vatRefused from '../assets/projects/vatmatch-refused.png';
import revrazeCover from '../assets/projects/revraze-cover.jpg';
import revrazeStart from '../assets/projects/revraze-start.jpg';
import revrazeRace from '../assets/projects/revraze-race.jpg';
import revrazeKandy from '../assets/projects/revraze-kandy.jpg';
import swiftDashboard from '../assets/projects/swifttrack-dashboard.png';
import swiftDelivery from '../assets/projects/swifttrack-delivery.png';
import swiftQueues from '../assets/projects/swifttrack-queues.png';
import nexbusCover from '../assets/projects/nexbus-cover.png';
import nexbusDashboard from '../assets/projects/nexbus-dashboard.webp';
import nexbusStaff from '../assets/projects/nexbus-staff.webp';
import nexbusAnalytics from '../assets/projects/nexbus-analytics.webp';

export interface Link { label: string; href: string }

/** 11.9 and '%' give "11.9%", 6.46 and 'MB' give "6.46 MB". */
export const amount = (value: number, unit: string) => (unit === '%' ? `${value}%` : `${value} ${unit}`);

export type Proof = { text: string; source?: Link } & (
  | { kind: 'compare'; before: { label: string; value: number }; after: { label: string; value: number }; unit: string }
  | { kind: 'checks'; count: number }
  | { kind: 'share'; percent: number; label: string }
);

export interface Section {
  title: string;
  body: string[];
  image?: { src: ImageMetadata; alt: string; caption: string };
  code?: { label: string; text: string }[];
  steps?: { name: string; result: string }[];
  bars?: { unit: string; rows: { label: string; value: number }[]; caption: string };
  source?: Link;
}

export interface Project {
  slug: string;
  name: string;
  status?: string; // shown as a label beside the name
  tagline: string;
  context: string;
  myPart: string;
  proof?: Proof;
  stack: string[];
  repo?: string;
  live?: Link;
  colour: { panel: string; text: string; accent: string };
  cover?: { src: ImageMetadata; alt: string; fill?: boolean };
  onHome: 'large' | 'small' | 'hidden';
  role: string;
  team: string;
  year: string;
  short: { problem: string; did: string; result: string };
  sections: Section[];
  limits: string;
}

const gh = 'https://github.com/gayashan-indrasankha';
const lifeos = `${gh}/LifeOS`;
const swift = `${gh}/Middleware-Architecture-for-SwiftLogistics`;
const nexbus = `${gh}/NexBus`;

// Source links point at a fixed commit, so they keep matching the text here.
const lifeosAt = `${lifeos}/blob/09fac8f`;
const swiftAt = `${swift}/blob/8ea154a`;
const nexbusAt = `${nexbus}/blob/c16d0ee`;

export const projects: Project[] = [
  {
    slug: 'vatmatch',
    name: 'VatMatch',
    status: 'In progress',
    tagline: 'Checks a company’s purchase records against the VAT invoices its suppliers reported.',
    context: 'Solo project, started December 2026. It uses made-up data and isn’t connected to any tax system.',
    myPart:
      'I decide what it does, how it’s designed and when it’s good enough. AI coding agents write most of the code in small tasks, and each task has to pass automated tests before it’s merged.',
    proof: {
      kind: 'compare',
      before: { label: 'Similarity', value: 11.9 },
      after: { label: 'VatMatch', value: 0.006 },
      unit: '%',
      text: 'Wrong automatic matches in 320,000 generated records, compared with picking the most similar invoice.',
    },
    stack: ['Java 21', 'Spring Boot', 'PostgreSQL', 'React', 'TypeScript', 'Docker', 'GitHub Actions'],
    colour: { panel: '#cfdcf5', text: '#0f1c3f', accent: '#1e40af' },
    cover: { src: vatRecords, alt: 'VatMatch records page for October 2026, listing each purchase with its result and the reason' },
    onHome: 'large',
    role: 'Product owner and developer, working with AI coding agents',
    team: 'Just me',
    year: 'December 2026, in progress',
    short: {
      problem: 'Before a company can claim back the VAT on a purchase, its records and its suppliers’ invoices have to agree. Invoice numbers get shortened or mistyped, so checking thousands by hand is slow.',
      did: 'I decided what it should do and how it should be built, and directed AI coding agents to write and test it.',
      result: 'It matches a month of records, explains every mismatch in plain words, and lets an approver accept the safe ones together.',
    },
    sections: [
      {
        title: 'Leaving doubtful cases to a person',
        body: [
          'A wrong match means a wrong tax claim, so the rules avoid guessing. They look for the same invoice number first, then a shortened number, then one with a single typing slip. The amounts have to agree every time.',
          'If two invoices could fit, the record is marked Unclear and a person decides. In the test data that happened for 18,322 of 320,000 records.',
        ],
        image: { src: vatRecord, alt: 'VatMatch record page comparing the amounts in the company’s books with the supplier’s invoice', caption: 'A mismatch, with both sides and the reason. All companies and amounts are made up.' },
      },
      {
        title: 'Measuring the rules against simpler ones',
        body: [
          'Four methods ran on the same 64 generated months, where the right answer was known. Exact matching made no mistakes but found only about half of the matches. Picking the most similar invoice found 95% and got 11.9% of its matches wrong.',
          'VatMatch’s rules found 98% with 16 wrong matches out of 269,264. The mistakes in the data are generated, so these figures compare the methods. They don’t predict results for a real company.',
        ],
        bars: {
          unit: '%',
          rows: [
            { label: 'VatMatch’s rules', value: 98.3 },
            { label: 'Most similar invoice', value: 95.2 },
            { label: 'Tidied numbers', value: 81.7 },
            { label: 'Exact numbers', value: 49.1 },
          ],
          caption: 'Share of the true matches each method found.',
        },
      },
      {
        title: 'Refusing an approval that is out of date',
        body: [
          'An approver might open the list at 10:00 and approve it at 10:06, while a colleague uploads a credit note in between. Each result remembers when it last changed. If anything selected has changed since the list was opened, nothing is approved and the screen names the record.',
          'Clicking twice counts as one approval, and the person who prepares records can’t approve them.',
        ],
        image: { src: vatRefused, alt: 'VatMatch message saying nothing was approved because one record changed after the list was opened', caption: 'One of 1,017 selected records had changed, so nothing was approved.' },
      },
      {
        title: 'Treating uploaded files as unsafe',
        body: [
          'Suppliers’ invoices arrive as XML, which can be written to read files from the server. VatMatch refuses any file that declares a document type, limits how deeply it can be nested, and checks the size of a zip while unpacking it.',
        ],
      },
    ],
    limits:
      'It’s still being built. The public demo, browser tests, cloud deployment and speed measurements aren’t finished, and the code is private for now. I’m happy to walk through it in an interview.',
  },
  {
    slug: 'lifeos',
    name: 'LifeOS',
    tagline: 'A planning app that connects long-term goals to this week’s tasks.',
    context: 'Solo project, 2026. Live on the web, with Windows and Android builds.',
    myPart:
      'I designed, built, tested and deployed all of it: the interface, a PostgreSQL database with 37 tables, and a release pipeline that runs unit, database and browser tests on every pull request to main.',
    proof: {
      kind: 'compare',
      before: { label: 'Before', value: 6.46 },
      after: { label: 'After', value: 0.79 },
      unit: 'MB',
      text: 'I found why the Week page was slow and made it 88% smaller.',
      source: { label: 'Performance report', href: `${lifeosAt}/docs/POPULATED_ACCOUNT_PERFORMANCE.md` },
    },
    stack: ['TypeScript', 'Next.js', 'PostgreSQL', 'Drizzle ORM', 'Vitest', 'Playwright', 'GitHub Actions'],
    repo: lifeos,
    live: { label: 'Live app (sign-in needed)', href: 'https://lifeos-gayashan-2026.vercel.app' },
    colour: { panel: '#081745', text: '#ffffff', accent: '#0f42d8' },
    cover: { src: lifeosCover, alt: 'LifeOS running on a phone and in a browser, showing today’s tasks and a monthly habit tracker', fill: true },
    onHome: 'large',
    role: 'Sole developer',
    team: 'Just me',
    year: '2026',
    short: {
      problem: 'Goals, tasks and habits usually live in separate tools, so it’s hard to tell whether a busy week moved anything forward.',
      did: 'I built one app for goals, weekly planning, daily tasks and monthly review, and took it from data model to deployment.',
      result: 'It runs in production on the web, and the Windows and Android builds can work fully offline.',
    },
    sections: [
      {
        title: 'Finding a page that was eight times too big',
        body: [
          'The Week page was slow on a heavily used account. Read-only checks on the data showed 23 tasks holding 1,015 checklist items, and the page was rendering an edit form for every one of them, even inside closed lists.',
          'I changed the lists to create their contents only when someone opens them, then measured the same anonymised data again. The page went from 6.46 MB of HTML to 0.79 MB.',
        ],
        image: { src: lifeosWeek, alt: 'LifeOS week planner with tasks grouped by day', caption: 'The Week page, shown with a demo account.' },
        source: { label: 'Performance report', href: `${lifeosAt}/docs/POPULATED_ACCOUNT_PERFORMANCE.md` },
      },
      {
        title: 'Keeping each user’s data separate',
        body: [
          'The user ID comes only from the server-side session, never from a form. The database also enforces ownership: a task can only link to a goal or project that belongs to the same account.',
          'Saving a time block takes a short lock for that user and re-checks for overlaps inside the transaction. Two open tabs can’t both claim the same slot.',
        ],
        source: { label: 'Scheduling code', href: `${lifeosAt}/lib/actions/life-actions.ts` },
      },
      {
        title: 'Changing a plan without rewriting the past',
        body: [
          'If you move the gym from Monday to Tuesday, last month’s report shouldn’t say you missed your Tuesdays. Habits and time blocks store dated versions of each rule, and the app uses whichever version applied on the day it’s showing.',
        ],
        image: { src: lifeosGoals, alt: 'LifeOS goals and projects page with milestones and progress bars', caption: 'Projects show their milestones and the next task.' },
        source: { label: 'Engineering notes', href: `${lifeosAt}/README.md#engineering-highlights` },
      },
      {
        title: 'Tests that run before a release',
        body: [
          'GitHub Actions runs type checks, linting, 30 unit-test files, 11 database integration suites and 20 Playwright browser specs on pushes and pull requests to main. The main branch deploys to Vercel.',
          'The database suites build older versions of the schema, fill them with data, upgrade them and check that nothing was lost.',
        ],
        source: { label: 'Pipeline configuration', href: `${lifeosAt}/.github/workflows/ci.yml` },
      },
    ],
    limits: 'Live refresh works between devices signed in to the cloud version. Moving data between an offline install and the cloud account is a manual export and import.',
  },
  {
    slug: 'swifttrack',
    name: 'SwiftTrack',
    tagline: 'Middleware that lets three incompatible logistics systems work on the same order.',
    context: 'University team project, six people, 2026.',
    myPart:
      'I was the integration and QA engineer. Each service worked on its own, but orders never finished. I traced the fault to two services that disagreed about the shape of a message, fixed it, and wrote the test suite that now covers the whole order.',
    proof: {
      kind: 'checks',
      count: 24,
      text: '24 of 24 automated checks pass. They run on every pull request.',
      source: { label: 'Test results', href: `${swiftAt}/README.md#-verified-behaviour` },
    },
    stack: ['Node.js', 'Express', 'RabbitMQ', 'PostgreSQL', 'Docker', 'SOAP', 'REST', 'TCP'],
    repo: swift,
    colour: { panel: '#cfe6da', text: '#0c2a1f', accent: '#17694a' },
    cover: { src: swiftDashboard, alt: 'SwiftTrack client dashboard listing recent delivery orders and their status' },
    onHome: 'large',
    role: 'Integration and QA engineer',
    team: 'Six people',
    year: '2026',
    short: {
      problem: 'A logistics company has three systems that speak SOAP, REST and raw TCP. One delivery order has to pass through all of them.',
      did: 'I got the separately built services working together, fixed the bugs between them and automated the end-to-end tests.',
      result: 'An order placed while the routing service is down waits in the queue, then finishes when the service comes back.',
    },
    sections: [
      {
        title: 'The bug that no single service could show',
        body: [
          'Every service processed its part of an order, but the order was never marked complete. There was no error and no log line.',
          'The gateway expected an order code at the top level of each event. The routing service sent a whole route, with order codes nested inside its stops. The gateway found no code, so it ignored the event. I changed the gateway to read each stop and match it to its order.',
        ],
        code: [
          { label: 'What the gateway looked for', text: '{\n  "data": {\n    "order_code": "…"\n  }\n}' },
          { label: 'What the routing service sent', text: '{\n  "data": {\n    "route_id": "…",\n    "stops": [\n      { "order_code": "…" }\n    ]\n  }\n}' },
        ],
        source: { label: 'Full write-up', href: `${swiftAt}/README.md` },
      },
      {
        title: 'Testing the whole order, including failure',
        body: [
          'I wrote a script that uses the system the way a client and a driver would, from login to signed delivery. It also triggers a failure on purpose and checks that the order is marked as failed.',
          'A second suite checks that live updates reach only the client who owns the order. Together they make 24 checks, and both run in GitHub Actions.',
        ],
        image: { src: swiftDelivery, alt: 'SwiftTrack proof of delivery form with a recipient name and drawn signature', caption: 'Proof of delivery, one of the steps the script covers.' },
        source: { label: 'End-to-end test script', href: `${swiftAt}/tests/e2e.ps1` },
      },
      {
        title: 'What happens when a service goes down',
        body: ['I stopped the routing service in the middle of the flow to see whether the order survived. It did, with no manual step.'],
        steps: [
          { name: 'Stop the routing service', result: 'Routing is offline' },
          { name: 'Place an order', result: 'Accepted. The client isn’t blocked' },
          { name: 'Check the queue', result: 'One message waiting, no consumers' },
          { name: 'Start the routing service', result: 'It reconnects and picks up the message' },
          { name: 'Check the order', result: 'Assigned and recorded as complete' },
        ],
        image: { src: swiftQueues, alt: 'RabbitMQ management page listing three durable queues', caption: 'Each service has its own durable queue in RabbitMQ.' },
        source: { label: 'Recorded results', href: `${swiftAt}/README.md#-verified-behaviour` },
      },
    ],
    limits:
      'This is a university project. A message that fails while it’s being processed is dropped, because there is no dead-letter queue yet, and a failed order isn’t undone in the routing or warehouse systems. I’d add retries, a dead-letter queue and contract tests between services next.',
  },
  {
    slug: 'revraze',
    name: 'Revraze',
    status: 'In progress',
    tagline: 'A 3D racing game set in Sri Lanka, for Windows and Android.',
    context: 'Solo project, 2026. Not released yet.',
    myPart:
      'I decide what the game is and how it should play, and build it with AI coding agents in Unreal Engine and C++. Design choices are settled by measuring them, on this PC and on a mid-range phone.',
    proof: {
      kind: 'checks',
      count: 49,
      text: '49 of 49 automated tests pass, covering race rules, car handling, computer rivals and online play.',
    },
    stack: ['Unreal Engine 5.9', 'C++', 'Android', 'Multiplayer networking'],
    colour: { panel: '#1f1530', text: '#ffffff', accent: '#0d6b5b' },
    cover: { src: revrazeCover, alt: 'Four cars racing at dusk past the Lotus Tower in Revraze', fill: true },
    onHome: 'small',
    role: 'Designer and developer, working with AI coding agents',
    team: 'Just me',
    year: '2026, in progress',
    short: {
      problem: 'A detailed city with several cars is a lot for a mid-range phone to draw 30 times a second.',
      did: 'I moved my earlier browser game to Unreal Engine and directed the work on roads, cars, rivals and online races.',
      result: 'You can race three rivals on two circuits. Races between up to four players work in tests on one PC.',
    },
    sections: [
      {
        title: 'Choosing the online design by measuring it',
        body: [
          'In an online race, both players should see the cars in the same place. I had two designs built and compared: Unreal’s own physics prediction, and one where each car runs on its driver’s device and the host checks it.',
          'With a 150 ms delay and 2% of messages lost, the second design was closer in every test that compared them, so the game uses it.',
        ],
        bars: {
          unit: 'm',
          rows: [
            { label: 'Unreal’s prediction', value: 0.46 },
            { label: 'Driver’s device', value: 0.12 },
          ],
          caption: 'Average position error of the other car over laps, two games on one PC. Unreal’s figure is after its display delay is taken out.',
        },
        image: { src: revrazeRace, alt: 'Revraze race display with position, rivals, lap time and speed on the Colombo circuit', caption: 'In-game picture from the Colombo circuit, with the computer driving.' },
      },
      {
        title: 'Keeping it smooth on a mid-range phone',
        body: [
          'The test phone is an Infinix NOTE 50. An early street scene ran at 18 frames a second by day and 15 at night on medium settings. Measuring each change separately showed what was worth cutting, and it now averages 28 to 30.',
          'Some frames still take longer at night and in rain, and the newest builds haven’t been run on the phone yet.',
        ],
        image: { src: revrazeStart, alt: 'Start line of the Colombo circuit in Revraze with four cars on the grid', caption: 'The start in Colombo, on PC.' },
      },
      {
        title: 'Roads and cars as data',
        body: [
          'The Colombo circuit is 1.5 km long with 317 buildings, and the town is generated from a data file. The Kandy circuit is 2.2 km and climbs 44 metres. Cars are data files too: the second one runs on the same code as the first.',
        ],
        image: { src: revrazeKandy, alt: 'A car on the hillside Kandy circuit in Revraze', caption: 'The Kandy circuit, on PC.' },
      },
    ],
    limits:
      'Online races have only been tested with several copies on one PC, not between a PC and a phone. Some scenery comes from free libraries and Unreal’s own content. The code is private, and I’m happy to walk through it in an interview.',
  },
  {
    slug: 'nexbus',
    name: 'NexBus',
    tagline: 'Bus tracking and fleet management for Sri Lankan operators.',
    context: 'University team project, four developers, 2025 to 2026.',
    myPart:
      'I led the module that private bus owners use to run their business: eight pages for buses, staff, attendance, earnings and performance. Every query is limited to the signed-in owner, so one company can’t see another’s data.',
    proof: {
      kind: 'share',
      percent: 80,
      label: '14,800 of 18,600 lines',
      text: 'I wrote about 80% of the owner module’s code, measured with git blame.',
      source: { label: 'Contribution breakdown', href: `${nexbusAt}/README.md` },
    },
    stack: ['PHP', 'MySQL', 'JavaScript', 'AJAX', 'Chart.js', 'MVC'],
    repo: nexbus,
    colour: { panel: '#22040c', text: '#ffffff', accent: '#8a1538' },
    cover: { src: nexbusCover, alt: 'NexBus owner earnings dashboard beside the passenger live map on a phone', fill: true },
    onHome: 'small',
    role: 'Lead developer, private bus owner module',
    team: 'Four developers',
    year: '2025 to 2026',
    short: {
      problem: 'Many bus operators still run on paper logs and phone calls, with no live view of their fleet.',
      did: 'I led the private bus owner module across database, backend, frontend and interface design.',
      result: 'Owners get one place to manage buses, staff, attendance and earnings, and to compare driver reliability.',
    },
    sections: [
      {
        title: 'One system, many companies, separate data',
        body: [
          'Several bus companies share the same database. Every query in the owner module is limited to the signed-in operator, and ownership is checked again before each update or delete.',
          'Deleting a bus touches its trips, assignments, timetables and earnings. I group those changes in one transaction, so a failure part-way through leaves nothing half-deleted.',
        ],
        image: { src: nexbusDashboard, alt: 'NexBus owner dashboard with fleet totals, a live map and fleet status', caption: 'The owner dashboard, with a live map of that owner’s buses.' },
        source: { label: 'Owner module code', href: `${nexbusAt}/controllers/BusOwnerController.php` },
      },
      {
        title: 'Turning GPS data into a reliability score',
        body: [
          'Raw GPS data doesn’t tell an owner which drivers are reliable. I wrote a score in SQL that combines punctuality, average delay and speed violations. It still works for buses that only have live data and no stored history.',
        ],
        code: [
          { label: 'Driver reliability', text: 'score = 0.45 × on-time score\n      + 0.35 × (100 − 6 × average delay in minutes)\n      + 0.20 × (100 − 100 × speed violations)' },
        ],
        image: { src: nexbusAnalytics, alt: 'NexBus performance charts for bus status, delays by route and revenue', caption: 'Performance charts for the owner’s fleet.' },
        source: { label: 'Technical decisions', href: `${nexbusAt}/README.md` },
      },
      {
        title: 'A record of every staff change',
        body: ['When an owner suspends or reinstates a driver, the system stores the old status, the new status, the reason and the time. Suspended staff can’t be marked for attendance.'],
        image: { src: nexbusStaff, alt: 'NexBus staff page listing drivers with their licence and status', caption: 'The staff registry, with sample data.' },
      },
    ],
    limits: 'The live GPS feed and the other six roles were built by the team. My part was the owner module, plus fixes in shared code.',
  },
  {
    slug: 'bizflows',
    name: 'BizFlows',
    tagline: 'A shared canvas where teams build workflows from reusable steps.',
    context: 'UCSC industry project, five people, 2025 to present.',
    myPart: 'I work on sign-in and permissions, the visual builder, and the library of steps it uses.',
    stack: ['TypeScript', 'Next.js', 'NestJS', 'PostgreSQL', 'Prisma', 'Docker', 'Jest'],
    colour: { panel: '#ffdcc2', text: '#2b1608', accent: '#a03f12' },
    onHome: 'hidden',
    role: 'Software Engineering Team Member',
    team: 'Five people, mentored by FactN Software',
    year: 'July 2025 to present',
    short: {
      problem: 'Teams need one place to design a workflow, control who can edit it, and catch steps that don’t fit together.',
      did: 'I built authentication, access control and audit logging, plus core parts of the builder and its step library.',
      result: 'The editor flags steps that can’t connect as people work, and the server checks the design again before saving.',
    },
    sections: [
      {
        title: 'Who can sign in, and what they can change',
        body: [
          'I implemented sign-in with JWTs and refresh-token rotation, so a session can be renewed without keeping one long-lived token. Role checks run before anyone reaches a workspace or project, and important changes go to an audit log.',
          'These services are covered by Jest unit and end-to-end tests.',
        ],
      },
      {
        title: 'A versioned library of steps',
        body: ['Every step in the builder has a defined input and output. Steps are versioned, so a saved workflow keeps using the version it was built with when a newer one is released.'],
      },
      {
        title: 'Working in a team',
        body: ['We’re five people across development, QA and business analysis. Work is planned in Jira and goes through pull requests and code review, with a Senior Software Engineer from FactN Software as our mentor.'],
      },
    ],
    limits: 'The repository is private, so there’s no code to link to. The current version covers designing, checking and saving workflows. I’m happy to talk through my part in an interview.',
  },
];

// Only just started, so it has no screenshots or results yet, and gets a short card instead of a page.
// When the vehicle counter has a test result and a working page, move it into the list above and delete this.
export const starting = {
  name: 'TrafficTwin AI',
  status: 'In progress',
  tagline: 'A web app that will show recorded traffic, forecast it up to an hour ahead and test road closures.',
  context: 'University machine learning project, five people, started December 2026.',
  myPart:
    'I planned the work with the team, set up the repository, and built the first version of the server with an AI coding agent. My machine learning part comes next: counting vehicles in recorded road video. There are no results to show yet.',
  parts: [
    { name: 'Team plan', note: 'Tasks, owners and order', done: true },
    { name: 'Repository and checks', note: 'Tests run on every pull request', done: true },
    { name: 'First version of the server', note: 'FastAPI, SQLite and background jobs', done: true },
    { name: 'Vehicle counter', note: 'Counts by direction and vehicle type', done: false },
  ],
  stack: ['Python', 'FastAPI', 'SQLite', 'pytest', 'GitHub Actions'],
  links: [
    { label: 'Code', href: `${gh}/TrafficTwin-AI` },
    { label: 'Server pull request', href: `${gh}/TrafficTwin-AI/pull/15` },
  ],
  colour: { panel: '#fbe2a1', accent: '#7a4f00' },
};
