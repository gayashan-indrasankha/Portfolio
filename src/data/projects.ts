// Every project on the site. BizFlows has its own section, and the order of the others is their order on the home page.
// Figures come from each project's repository. When the code is public, keep the source link next to the number.
import type { ImageMetadata } from 'astro';
import bizEditor from '../assets/projects/bizflows-editor.png';
import bizLoop from '../assets/projects/bizflows-loop.png';
import bizApp from '../assets/projects/bizflows-app.png';
import vatRecords from '../assets/projects/vatmatch-records.png';
import vatRecord from '../assets/projects/vatmatch-record.png';
import vatRefused from '../assets/projects/vatmatch-refused.png';
import trafficClosure from '../assets/projects/traffictwin-closure.png';
import trafficCount from '../assets/projects/traffictwin-count.png';
import lifeosCover from '../assets/projects/lifeos-cover.png';
import lifeosWeek from '../assets/projects/lifeos-week.png';
import lifeosGoals from '../assets/projects/lifeos-goals.png';
import swiftDashboard from '../assets/projects/swifttrack-dashboard.png';
import swiftDelivery from '../assets/projects/swifttrack-delivery.png';
import swiftQueues from '../assets/projects/swifttrack-queues.png';
import pathMatches from '../assets/projects/pathai-matches.png';
import pathCheck from '../assets/projects/pathai-check.png';
import pathGrading from '../assets/projects/pathai-grading.png';
import nexbusCover from '../assets/projects/nexbus-cover.png';
import nexbusDashboard from '../assets/projects/nexbus-dashboard.webp';
import nexbusStaff from '../assets/projects/nexbus-staff.webp';
import nexbusAnalytics from '../assets/projects/nexbus-analytics.webp';

export interface Link { label: string; href: string }

/** 11.9 and '%' give "11.9%", 6.46 and 'MB' give "6.46 MB", and no unit gives the number alone. */
export const amount = (value: number, unit: string) => (unit === '%' ? `${value}%` : `${value} ${unit}`.trim());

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
  steps?: { name: string; result: string }[]; // in order, so they are numbered
  results?: { name: string; result: string }[];
  bars?: { unit: string; rows: { label: string; value: number }[]; caption: string };
  source?: Link;
}

export interface Project {
  slug: string;
  name: string;
  kind: string; // two or three words, shown under the model on the opening screen
  tagline: string;
  context: string;
  problem: string; // what the business or its users struggle with
  myPart: string;
  proof?: Proof;
  stack: string[];
  repo?: string; // leave out while the repository is private, or the link will be dead
  live?: Link;
  steps: string[]; // what the four moments of the 3D model show. The model is made in models/scenes.py
  cover: { src: ImageMetadata; alt: string };
  role: string;
  team: string;
  year: string;
  result: string;
  rules: { need: string; built: string }[]; // what the business needs, and what I built because of it
  sections: Section[];
  limits: string;
}

const gh = 'https://github.com/gayashan-indrasankha';
const vatmatch = `${gh}/VatMatch`;
const lifeos = `${gh}/LifeOS`;
const swift = `${gh}/Middleware-Architecture-for-SwiftLogistics`;
const nexbus = `${gh}/NexBus`;
const traffic = `${gh}/TrafficTwin-AI`;
const pathai = `${gh}/AI-Driven-Skill-to-Career-Pathway-Predictor`;

// Source links point at a fixed commit, so they keep matching the text here.
const vatmatchAt = `${vatmatch}/blob/65c5482`;
const lifeosAt = `${lifeos}/blob/705ce5e`;
const swiftAt = `${swift}/blob/8ea154a`;
const nexbusAt = `${nexbus}/blob/c16d0ee`;
const trafficAt = `${traffic}/blob/7aa2cd5`;
const pathaiAt = `${pathai}/blob/38690e3`;

export const bizflows: Project = {
  slug: 'bizflows',
  name: 'BizFlows',
  kind: 'Low-code platform',
  tagline: 'A visual builder that turns a drawing of a business process into a working app.',
  context: 'UCSC industry project with FactN Software.',
  problem:
    'Every company runs on small processes, such as checking supplier prices or approving orders. They’re too specific to buy and too small to justify a development team, so they end up in spreadsheets.',
  myPart:
    'I worked on both sides of the platform: the workflow editor people see, and the checks, publishing and app runtime behind it. I also built sign-in, workspaces, app data and the admin area.',
  stack: ['TypeScript', 'Next.js', 'React', 'NestJS', 'PostgreSQL', 'Prisma', 'Docker', 'Jest'],
  steps: ['Place ready-made parts', 'Connect them into a flow', 'Checks find a loop', 'Publish it as an app'],
  cover: { src: bizEditor, alt: 'BizFlows editor with a supplier price workflow: an HTTP request feeding a table and a chart' },
  role: 'Software engineer, full stack',
  team: 'Five people, mentored by a Senior Software Engineer at FactN Software',
  year: 'May 2026 to present',
  result:
    'Someone who doesn’t write code can design a workflow, see exactly what’s wrong with it, and publish it as an app their team opens at its own address.',
  rules: [
    {
      need: 'People keep improving an app while others are using it.',
      built: 'Publishing saves a locked copy. Edits stay in the draft until someone publishes the next version.',
    },
    {
      need: 'A process that loops back on itself never finishes, and it’s hard to spot in a large drawing.',
      built: 'The checks find every loop and mark the exact steps and connections that form it.',
    },
    {
      need: 'Two people may save and publish at the same moment.',
      built: 'Publishing locks the workflow, checks it again, and refuses if it changed since the last look.',
    },
    {
      need: 'Running the platform isn’t the same as working inside a customer’s workspace.',
      built: 'Platform owners and workspace members have separate roles, checked on the server for every request.',
    },
  ],
  sections: [
    {
      title: 'Finding every loop in a workflow',
      body: [
        'The simple way is to walk the workflow and stop at any step seen twice. That finds a loop, but can miss others that overlap with it, so people would fix one problem and meet the next.',
        'I used a strongly connected components algorithm (Kosaraju’s) instead. It finds every group of steps that can reach each other, and its time grows only in step with the size of the workflow. I wrote it without recursion, so a very long workflow can’t crash it.',
      ],
      image: { src: bizLoop, alt: 'BizFlows validation report marking the three steps and connections that form a circular dependency', caption: 'The report names the problem, and the canvas marks the steps that cause it. Sample data.' },
    },
    {
      title: 'Publishing without surprises',
      body: [
        'What passes the checks has to be exactly what goes live. The server never trusts an earlier report: it locks the workflow, loads it again, repeats all the checks and only then saves the version. All of that happens in one database transaction, so a failure leaves the running app as it was.',
        'Each version also keeps the exact release of every part it uses. An app built last month keeps working when a part gets an update.',
      ],
      image: { src: bizApp, alt: 'A published BizFlows app showing a table of customer orders and a chart of order totals', caption: 'The same kind of workflow after publishing, running as an app. Sample data.' },
    },
    {
      title: 'Apps that people can rely on',
      body: [
        'I built the parts that published apps are made of, such as forms, tables, charts and dashboards, and the data models that store their records.',
        'For the people running it, I added a log of every run, limits on time and retries, performance figures, and admin pages for users and workspaces. Sign-in uses short-lived tokens that are replaced as they’re used, so a stolen one stops working quickly.',
      ],
    },
    {
      title: 'How the team worked',
      body: [
        'A Senior Software Engineer from FactN Software guided the project. Five of us, across development, QA and business analysis, worked in one codebase, so my code had to make sense to the people building on it.',
      ],
      steps: [
        { name: 'Plan', result: 'Work was split into Jira stories, each with its own number' },
        { name: 'Build', result: 'One branch per story, with commit messages in a shared format' },
        { name: 'Review', result: 'Pull requests and code review before merging' },
        { name: 'Test', result: '195 test files across the web app, the server and the shared code' },
        { name: 'Write it down', result: 'A note on what was built, why, and how it was checked' },
      ],
    },
  ],
  limits:
    'The code belongs to the industry project and is private, so I can’t link to it. In an interview I can walk through the design and the parts I built. The screens here use sample data.',
};

export const projects: Project[] = [
  {
    slug: 'vatmatch',
    name: 'VatMatch',
    kind: 'VAT checking',
    tagline: 'Checks a company’s purchase records against the VAT invoices its suppliers reported.',
    context: 'Solo project, December 2026. All companies and amounts in it are made up.',
    problem:
      'Sri Lanka is moving to national e-invoicing. Before a company can claim back the VAT on a purchase, its own books and its supplier’s invoice have to agree. A wrong match means a wrong tax claim.',
    myPart:
      'I worked out the rules, designed the system and decided when each part was good enough. AI coding agents wrote most of the code in small tasks, and nothing was merged until its tests passed.',
    proof: {
      kind: 'compare',
      before: { label: 'Similarity', value: 11.879 },
      after: { label: 'VatMatch', value: 0.006 },
      unit: '%',
      text: 'Wrong matches among those accepted automatically, in 320,000 generated records. “Similarity” picks the invoice that looks most alike.',
      source: { label: 'Measured results', href: `${vatmatchAt}/docs/benchmarks/matching.md` },
    },
    stack: ['Java 21', 'Spring Boot', 'PostgreSQL', 'React', 'TypeScript', 'Docker', 'GitHub Actions'],
    steps: ['A record meets an invoice', 'Number and VAT are compared', 'One pair doesn’t agree', 'A person decides'],
    cover: { src: vatRecords, alt: 'VatMatch records page for October 2026, listing each purchase with its result and the reason' },
    repo: vatmatch,
    role: 'Product owner and developer, working with AI coding agents',
    team: 'Just me',
    year: 'December 2026',
    result: 'A month of records is matched, every mismatch is explained in plain words, and up to 5,000 safe records are approved in one step.',
    rules: [
      {
        need: 'The same invoice number is often written differently in two systems.',
        built: 'It looks for the same number, then a shortened one, then one with a single typing slip. The amounts have to agree every time.',
      },
      {
        need: 'A wrong approval claims the wrong amount of tax.',
        built: 'If two invoices could fit, nothing is guessed. The record is marked Unclear and goes to a person.',
      },
      {
        need: 'The person who prepares the records shouldn’t approve them.',
        built: 'Preparer and approver are separate roles, and the database enforces that as well as the screens.',
      },
      {
        need: 'A supplier can send a credit note after the approval.',
        built: 'The approval stays as it was, and the record is listed as needing an adjustment.',
      },
    ],
    sections: [
      {
        title: 'Measuring the rules against simpler ones',
        body: [
          'I had four methods run on the same 320,000 records, where the right answer was known. Matching only identical numbers made no mistakes, but found half of the matches. Picking the most similar invoice found 95%, and got 11.9% of them wrong.',
          'VatMatch’s rules found 98.3%, with 0.006% wrong.',
        ],
        bars: {
          unit: '%',
          rows: [
            { label: 'VatMatch’s rules', value: 98.3 },
            { label: 'Most similar invoice', value: 95.2 },
            { label: 'Tidied numbers', value: 81.68 },
            { label: 'Exact numbers', value: 49.14 },
          ],
          caption: 'Share of the true matches each method found.',
        },
        source: { label: 'All results', href: `${vatmatchAt}/docs/benchmarks/matching.md` },
        image: { src: vatRecord, alt: 'VatMatch record page comparing the amounts in the company’s books with the supplier’s invoice', caption: 'A mismatch, with both sides and the reason.' },
      },
      {
        title: 'Refusing an approval that is out of date',
        body: [
          'An approver might open the list at 10:00 and approve it at 10:06, while a colleague uploads a credit note in between. Each result remembers when it last changed. If anything selected has changed since the list was opened, nothing is approved and the screen names the record.',
          'Clicking twice counts as one approval.',
        ],
        image: { src: vatRefused, alt: 'VatMatch message saying nothing was approved because one record changed after the list was opened', caption: 'One of 1,017 selected records had changed, so nothing was approved.' },
      },
      {
        title: 'Fast enough for a real month',
        body: ['The national system lets a buyer approve 5,000 records at once, so I measured that size on my laptop. One unusual kind of data took 1,849 ms, and after a fix the same case took 12 ms.'],
        results: [
          { name: 'Match 5,000 records with 4,861 invoices', result: '47 ms' },
          { name: 'Approve 5,000 records in one request', result: '177 ms' },
          { name: 'Read and match a zip of 5,000 invoices', result: '2.36 seconds' },
        ],
      },
      {
        title: 'Treating uploaded files as unsafe',
        body: [
          'Suppliers’ invoices arrive as XML, which can be written to read files from the server. VatMatch refuses any file that declares a document type, limits how deeply it can be nested, and checks the size of a zip while unpacking it.',
        ],
      },
    ],
    limits:
      'The data is generated, so the figures compare the methods. They don’t predict the result for a real company, and VatMatch isn’t connected to any tax system.',
  },
  {
    slug: 'traffictwin',
    name: 'TrafficTwin AI',
    kind: 'ML traffic analysis',
    tagline: 'Counts traffic from video, forecasts it up to an hour ahead and tests road closures.',
    context: 'University machine learning project, five people, December 2026.',
    problem:
      'Closing a road is usually decided before anyone knows where its traffic will go. Planners need counts they can trust, a forecast, and a safe place to try the closure first.',
    myPart:
      'I led the planning, set up the repository and built the first version of the server. My machine learning part is the vehicle counter: a detector trained on video of a busy Colombo road, with a tracker that counts each vehicle once.',
    proof: {
      kind: 'compare',
      before: { label: 'As supplied', value: 7.31 },
      after: { label: 'Trained', value: 1.75 },
      unit: '',
      text: 'Vehicles counted wrongly per 15 seconds and direction, by type. Measured once, on a part of the video kept aside for the final test.',
      source: { label: 'Model card', href: `${trafficAt}/docs/research/RQ3_MODEL_CARD.md` },
    },
    stack: ['Python', 'RF-DETR', 'ByteTrack', 'OpenCV', 'FastAPI', 'SQLite', 'SUMO', 'Next.js', 'Docker'],
    repo: traffic,
    steps: ['A camera watches the road', 'Vehicles are counted by type', 'Traffic is forecast', 'A closure is tested safely'],
    cover: { src: trafficClosure, alt: 'TrafficTwin AI simulator with one road closed, showing 135 vehicles taking the detour and an average delay of 60.7 seconds' },
    role: 'Planning, server and vehicle counting, with AI coding agents',
    team: 'Five people, one machine learning experiment each',
    year: 'December 2026',
    result: 'One app shows recorded traffic, forecasts its speed up to an hour ahead and tries out a road closure before anyone closes the road.',
    rules: [
      {
        need: 'A measurement and a forecast look the same on a chart.',
        built: 'Every number is labelled as observed, simulated, estimated by a model or forecast.',
      },
      {
        need: 'Colombo’s roads are full of three-wheelers, and the public dataset behind the detector has no such type.',
        built: 'We labelled frames of our own video, and I trained the detector on them.',
      },
      {
        need: 'A model that has already seen the test looks better than it is.',
        built: 'Settings were chosen on one part of the video. The test part was used once, at the end.',
      },
      {
        need: 'Closing a road moves its traffic somewhere else.',
        built: 'The simulator reports how many vehicles took the detour and how long it delayed them.',
      },
    ],
    sections: [
      {
        title: 'When the right total was the wrong answer',
        body: [
          'Before training anything, I tried 1,056 combinations of settings. With the best one, the total came out almost perfect: 153 vehicles, against 155 counted by people. But it called most three-wheelers cars, so the count by type was the worst of all.',
          'If I’d reported only the total, I would have chosen the wrong model. I compared the versions by type instead, and training on our own frames was the change that worked.',
        ],
        bars: {
          unit: '',
          rows: [
            { label: 'Trained, small', value: 1.75 },
            { label: 'As supplied, small', value: 7.31 },
            { label: 'As supplied, larger', value: 8.25 },
            { label: 'Best settings, larger', value: 8.88 },
          ],
          caption: 'Vehicles counted wrongly per 15 seconds and direction, by type. Lower is better.',
        },
        image: { src: trafficCount, alt: 'TrafficTwin AI table comparing four versions of the vehicle counter in the final test', caption: 'The final test as the app shows it, limits included.' },
        source: { label: 'How it was evaluated', href: `${trafficAt}/docs/research/RQ3_MODEL_CARD.md` },
      },
      {
        title: 'From a video to a count',
        body: [
          'The detector (RF-DETR) finds vehicles in each frame, and the tracker (ByteTrack) follows each one from frame to frame. A vehicle counts once, when the bottom of its box crosses a line on the road. The camera was held by hand, so its small movements are corrected first.',
          'The training set was 124 frames. All five of us labelled and checked them, and an AI assistant then corrected many of the labels. It runs at about 18 frames a second on a laptop.',
        ],
      },
      {
        title: 'Trying a closure before closing a road',
        body: [
          'My teammates built the simulation and the forecasting models. I built the first version of the server that runs them as background jobs, so the page stays usable while a simulation works.',
          'In the run pictured above, closing one road sent all 135 vehicles through the detour and delayed them by 60.7 seconds on average.',
        ],
      },
      {
        title: 'What the team’s models achieved',
        body: ['Each model had to beat the best simple method, such as “the same as this time last week”. These results belong to my teammates.'],
        results: [
          { name: 'Traffic flow, 15 minutes ahead', result: '26% less error than the best simple method' },
          { name: 'Traffic flow, 60 minutes ahead', result: '41% less error' },
          { name: 'Travel time of a trip, at its start', result: '12% less error' },
        ],
        source: { label: 'Flow model card', href: `${trafficAt}/docs/research/RQ5_MODEL_CARD.md` },
      },
    ],
    limits:
      'The counting result holds for a later part of the same recording. Another road would need its own counting lines and a manual count first. The video shows faces and number plates, so it isn’t published.',
  },
  {
    slug: 'lifeos',
    name: 'LifeOS',
    kind: 'Planning app',
    tagline: 'A planning app that connects long-term goals to today’s tasks.',
    context: 'Solo project, 2026. Live on the web, with Windows and Android apps.',
    problem: 'Goals, tasks and habits usually live in separate tools, so it’s hard to tell whether a busy week moved anything forward.',
    myPart:
      'I designed, built, tested and deployed all of it: the interface, a PostgreSQL database with 40 tables, the Windows and Android apps, and the tests that run on every pull request.',
    proof: {
      kind: 'compare',
      before: { label: 'Before', value: 6.46 },
      after: { label: 'After', value: 0.79 },
      unit: 'MB',
      text: 'I found why the Week page was slow and made it 88% smaller.',
      source: { label: 'Performance report', href: `${lifeosAt}/docs/performance-large-accounts.md` },
    },
    stack: ['TypeScript', 'Next.js', 'React', 'PostgreSQL', 'Drizzle ORM', 'Vitest', 'Playwright', 'GitHub Actions'],
    repo: lifeos,
    live: { label: 'Live app (sign-in needed)', href: 'https://lifeos-gayashan-2026.vercel.app' },
    steps: ['Set a goal', 'Plan the week', 'Finish each day’s tasks', 'Reach the goal'],
    cover: { src: lifeosCover, alt: 'LifeOS running on a phone and in a browser, showing today’s tasks and a monthly habit tracker' },
    role: 'Sole developer',
    team: 'Just me',
    year: '2026',
    result: 'It runs in production on the web, and the Windows and Android apps can work fully offline.',
    rules: [
      {
        need: 'Moving a habit from Monday to Tuesday shouldn’t rewrite last month.',
        built: 'Every change of schedule is saved with its date. A report uses the schedule that applied on each day.',
      },
      {
        need: 'Someone may reorder today’s tasks on two devices at once.',
        built: 'Each save waits its turn, and the database allows only one task per position and day.',
      },
      {
        need: 'People plan on buses and trains too.',
        built: 'The Windows and Android apps carry the whole server and a PostgreSQL that runs on the device.',
      },
      {
        need: 'A stranger could register with your email address.',
        built: 'The emailed code only works together with the password chosen at sign-up.',
      },
    ],
    sections: [
      {
        title: 'Finding a page that was eight times too big',
        body: [
          'The Week page was slow on a heavily used account. Read-only checks on the data showed 23 tasks holding 1,015 checklist items, and the page was preparing an edit form for every one of them, even inside closed lists.',
          'I changed the lists to create their contents only when someone opens them, then measured the same data again. The page went from 6.46 MB of HTML to 0.79 MB.',
        ],
        image: { src: lifeosWeek, alt: 'LifeOS week page with tasks grouped by day', caption: 'The Week page, shown with a demo account.' },
        source: { label: 'Performance report', href: `${lifeosAt}/docs/performance-large-accounts.md` },
      },
      {
        title: 'Keeping each person’s data separate',
        body: [
          'The user’s identity comes only from the session on the server, never from a form. The database enforces ownership as well: it refuses a task that points to someone else’s goal, project or habit, even if the code above it has a bug.',
        ],
        image: { src: lifeosGoals, alt: 'LifeOS projects page with milestones and progress bars', caption: 'Projects show their milestones and the next task.' },
        source: { label: 'Database schema', href: `${lifeosAt}/lib/db/schema.ts` },
      },
      {
        title: 'Testing upgrades on old data',
        body: [
          'An update that loses someone’s history is worse than one that fails. The tests build the database as it was in each of 14 older versions, fill it with data, upgrade it and check that nothing is missing.',
          'Unit, database and browser tests run on every pull request. If the live database is behind the code, the release stops by itself.',
        ],
        source: { label: 'Pipeline configuration', href: `${lifeosAt}/.github/workflows/ci.yml` },
      },
    ],
    limits: 'The offline apps don’t sync with the website. Moving data between them is an export and an import.',
  },
  {
    slug: 'swifttrack',
    name: 'SwiftTrack',
    kind: 'Delivery middleware',
    tagline: 'Middleware that lets three incompatible logistics systems work on the same order.',
    context: 'University team project, six people, 2026.',
    problem: 'A delivery company runs three systems that speak different languages: SOAP, REST and raw TCP. One order has to pass through all of them without getting lost.',
    myPart:
      'I was the integration and QA engineer. Each service worked on its own, but orders never finished. I traced the fault to two services that disagreed about the shape of a message, fixed it, and wrote the tests that now cover the whole order.',
    proof: {
      kind: 'checks',
      count: 24,
      text: '24 of 24 automated checks pass. They run on every pull request.',
      source: { label: 'Test results', href: `${swiftAt}/README.md#-verified-behaviour` },
    },
    stack: ['Node.js', 'Express', 'RabbitMQ', 'PostgreSQL', 'Docker', 'SOAP', 'REST', 'TCP'],
    repo: swift,
    steps: ['An order arrives', 'A queue keeps it safe', 'Three systems get it', 'A driver delivers it'],
    cover: { src: swiftDashboard, alt: 'SwiftTrack client dashboard listing recent delivery orders and their status' },
    role: 'Integration and QA engineer',
    team: 'Six people',
    year: '2026',
    result: 'An order placed while the routing service is down waits in the queue, then finishes when the service comes back.',
    rules: [
      {
        need: 'A shop shouldn’t wait while three other systems answer.',
        built: 'The order is accepted straight away and put in a queue. The rest happens in the background.',
      },
      {
        need: 'The three systems can’t be replaced or changed.',
        built: 'Each one gets a small adapter that speaks its language, so the rest of the platform uses one format.',
      },
      {
        need: 'A client must see only their own orders.',
        built: 'Live updates go only to the owner of the order, and a test suite checks that.',
      },
      {
        need: 'The company has to prove that a parcel arrived.',
        built: 'The driver records the recipient’s name and signature at the door.',
      },
    ],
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
          'Together with the live update tests it makes 24 checks, and all of them run in GitHub Actions.',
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
          { name: 'Check the queue', result: 'One message waiting' },
          { name: 'Start the routing service', result: 'It reconnects and picks up the message' },
          { name: 'Check the order', result: 'Assigned and recorded as complete' },
        ],
        image: { src: swiftQueues, alt: 'RabbitMQ management page listing three durable queues', caption: 'Each service has its own durable queue in RabbitMQ.' },
        source: { label: 'Recorded results', href: `${swiftAt}/README.md#-verified-behaviour` },
      },
    ],
    limits:
      'A message that fails while it’s being processed is dropped, and a failed order isn’t undone in the routing or warehouse systems. For a real company I’d add retries, a queue for failed messages, and contract tests between the services.',
  },
  {
    slug: 'pathai',
    name: 'PathAI',
    kind: 'AI career matching',
    tagline: 'Measures what a student can do, and shows which careers it leads to in Sri Lanka.',
    context: 'Built for SLIIT Ignite Innovation 2026. I was the lead developer.',
    problem: 'Many IT students choose a career from word of mouth. Few know which roles fit what they can already do, what those roles pay here, or what to learn next.',
    myPart:
      'I led the development: system design, the API, the matching and scoring, the GitHub analysis, the Gemini features and the interface. A teammate improved the chatbot and the assessment screens.',
    proof: {
      kind: 'compare',
      before: { label: 'Larger', value: 8 },
      after: { label: 'Chosen', value: 2.5 },
      unit: 'seconds',
      text: 'I timed the Gemini models before choosing one. This is the best time of the larger models against the worst time of the one I picked.',
      source: { label: 'How the AI part works', href: `${pathaiAt}/README.md#ai-engineering` },
    },
    stack: ['React', 'Node.js', 'Express', 'MongoDB', 'Gemini API', 'GitHub API', 'Tailwind CSS'],
    repo: pathai,
    steps: ['Practical checks test skills', 'GitHub projects are scanned', 'Careers are scored', 'Gaps become a learning path'],
    cover: { src: pathMatches, alt: 'PathAI results ranking five careers, with data analyst at 99% and AI and machine learning engineer at 78%' },
    role: 'Lead full-stack developer',
    team: 'Me, with one contributor',
    year: '2026',
    result: 'A student gets ranked careers with the reasons, local salary ranges, the skills they’re missing and a plan to learn them.',
    rules: [
      {
        need: 'People are poor judges of their own level.',
        built: 'Eleven practical checks ask what the student can deliver in a real situation, and turn the answers into skill levels.',
      },
      {
        need: 'Foreign salary figures mislead students here.',
        built: 'Salaries are in rupees, and demand comes from SLASSCOM, the Export Development Board and the census department.',
      },
      {
        need: 'Nobody trusts a score they can’t question.',
        built: 'The score is a sum of six visible parts, and each career lists its strengths and gaps.',
      },
      {
        need: 'An AI service can be slow, full or down.',
        built: 'Every AI feature has a built-in answer to fall back on, and the server records why it was needed.',
      },
    ],
    sections: [
      {
        title: 'The AI that wasn’t answering',
        body: [
          'The career chatbot looked fine, but every reply was coming from the built-in fallback, because the Gemini model it used had been retired. The safety net had hidden the failure.',
          'I made the server log each fallback with its reason, then timed the models that were still available. The larger ones took 8 to 100 seconds. The one I chose answered in 1.5 to 2.5 seconds every time.',
        ],
        image: { src: pathGrading, alt: 'PathAI feedback on a student’s answer, scored 65 out of 100, with strengths, improvements and an ideal approach', caption: 'Gemini grades a workplace exercise and explains the score. Demo account.' },
        source: { label: 'AI engineering notes', href: `${pathaiAt}/README.md#ai-engineering` },
      },
      {
        title: 'A test nobody could pass',
        body: [
          'I worked out what a perfect student would score, and it was only 73%. The first version of the quiz never asked about 12 of the skills that careers required, so those points couldn’t be earned.',
          'I redesigned it as 11 checks that cover every required skill, and added the languages found in the student’s GitHub projects as extra evidence.',
        ],
        image: { src: pathCheck, alt: 'PathAI practical skill check asking what the student can do with CSV data and database queries', caption: 'Each check asks what you can do, not how good you think you are.' },
        source: { label: 'Challenges', href: `${pathaiAt}/README.md#challenges-i-solved` },
      },
      {
        title: 'A score you can check by hand',
        body: ['Skill fit matters most, but a career with no local demand isn’t much use to a student in Sri Lanka. These are the points each part can add, with the total limited to 100.'],
        bars: {
          unit: 'points',
          rows: [
            { label: 'Skill fit', value: 58 },
            { label: 'Interests', value: 16 },
            { label: 'Demand in Sri Lanka', value: 16 },
            { label: 'Work style', value: 5 },
            { label: 'Career goal', value: 5 },
            { label: 'Preferred industry', value: 3 },
          ],
          caption: 'The most points each part can add to a career’s score.',
        },
        source: { label: 'How the score works', href: `${pathaiAt}/README.md#how-the-algorithms-work` },
      },
      {
        title: 'Closing the way to an admin account',
        body: [
          'I found that any user could create an admin account or edit the careers everyone sees. The server now accepts only a fixed list of fields, and checks the role in the database on every request. Someone who loses admin rights loses them at once.',
        ],
        source: { label: 'Security notes', href: `${pathaiAt}/README.md#security-and-code-quality` },
      },
    ],
    limits:
      'I chose the weights in the score by judgement. They weren’t learned from real careers, because there’s no data yet on where these students ended up. That would be my next step.',
  },
  {
    slug: 'nexbus',
    name: 'NexBus',
    kind: 'Bus fleet system',
    tagline: 'Live bus tracking and fleet management for Sri Lankan operators.',
    context: 'University team project, four developers, 2025 to 2026.',
    problem: 'Many private bus owners run their business on paper logs and phone calls. They can’t see where their buses are, or which drivers they can rely on.',
    myPart:
      'I led the module that private bus owners use to run their business: the live map, buses, staff, attendance, earnings and performance, from the database to the screens.',
    proof: {
      kind: 'share',
      percent: 80,
      label: '14,800 of 18,600 lines',
      text: 'I wrote about 80% of the owner module’s code, measured with git blame.',
      source: { label: 'Contribution breakdown', href: `${nexbusAt}/README.md` },
    },
    stack: ['PHP', 'MySQL', 'JavaScript', 'Leaflet', 'Chart.js', 'MVC'],
    repo: nexbus,
    steps: ['Each owner has their fleet', 'Buses report where they are', 'Drivers get a score', 'Buses in repair stay off the road'],
    cover: { src: nexbusCover, alt: 'NexBus owner earnings dashboard beside the passenger live map on a phone' },
    role: 'Lead developer, private bus owner module',
    team: 'Four developers',
    year: '2025 to 2026',
    result: 'Owners get one place to follow buses, manage staff and earnings, and compare how reliable their drivers are.',
    rules: [
      {
        need: 'Competing companies share one system.',
        built: 'Every query is limited to the signed-in owner, and ownership is checked again before each change.',
      },
      {
        need: 'A bus in the workshop can’t run a route.',
        built: 'The rule sits inside the database update, so it holds even if two people act at the same moment.',
      },
      {
        need: 'One late trip doesn’t make a bad driver.',
        built: 'The score combines punctuality, average delay and speeding, with punctuality counting most.',
      },
      {
        need: 'Suspending a driver is a serious step.',
        built: 'The system keeps the old status, the new one, the reason and the time.',
      },
    ],
    sections: [
      {
        title: 'One system, many companies, separate data',
        body: [
          'Several bus companies share the same database, and none of them may see another’s buses or income. The live map asks for new positions every 15 seconds, and the server answers with that owner’s buses only.',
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
    limits: 'The live GPS feed and the pages for the other six roles were built by the team. My part was the owner module, plus fixes in shared code.',
  },
];
