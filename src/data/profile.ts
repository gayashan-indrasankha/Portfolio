// Everything about you lives here. Edit this file to update the home page, header and footer.

export const profile = {
  name: 'Gayashan Indrasankha',
  location: 'Kadawatha, Sri Lanka',
  claim: 'I build reliable software and AI systems that solve real-world problems.',
  intro:
    'I’m a final-year Information Systems undergraduate at UCSC. I take a system all the way: understanding what the business needs, then designing, building, testing, evaluating and deploying it.',
  metaDescription:
    'Final-year Information Systems undergraduate at UCSC, Sri Lanka, looking for a software engineering, AI or machine learning internship. Seven projects, with the business problem, the design decisions and measured results.',
  email: 'gayashanindrasankha@gmail.com',
  cv: '/Gayashan-Indrasankha-CV.pdf',
  github: 'https://github.com/gayashan-indrasankha',
  linkedin: 'https://www.linkedin.com/in/gayashan-indrasankha/',
  // Shown under the intro. Keep it current, or set it to '' to hide it.
  availability: 'Looking for a software engineering, AI or machine learning internship from January 2027, for 6 months.',
};

export const facts = [
  { label: 'Studying', value: 'BSc Information Systems, UCSC, graduating 2027' },
  { label: 'Industry project', value: 'BizFlows, mentored by FactN Software' },
  { label: 'Before software', value: 'A year in quality control and machining' },
];

// How I work, one step at a time, each with proof from a project.
export const approach = [
  { step: 'Understand', text: 'I learned how VAT claims work before writing a matching rule. A wrong match is a wrong tax claim, so VatMatch never guesses.', slug: 'vatmatch' },
  { step: 'Design', text: 'A live app shouldn’t change while someone edits it, so BizFlows publishes locked versions.', slug: 'bizflows' },
  { step: 'Build', text: 'LifeOS runs on the web, Windows and Android from one codebase, online or offline.', slug: 'lifeos' },
  { step: 'Test', text: 'A script takes a SwiftTrack order from login to signed delivery, and breaks one on purpose.', slug: 'swifttrack' },
  { step: 'Evaluate', text: 'Training cut the counting error in TrafficTwin AI from 7.31 to 1.75, on video kept aside for the test.', slug: 'traffictwin' },
  { step: 'Deploy', text: 'LifeOS is live. Tests run on every change, and a release stops if its database isn’t ready.', slug: 'lifeos' },
];

// Shown beside BizFlows, the industry project.
export const practices = [
  { name: 'Industry mentorship', text: 'A Senior Software Engineer at FactN Software mentored the team through the whole project.' },
  { name: 'Agile teamwork', text: 'Five of us, across development, QA and business analysis, split the work into Jira stories and delivered them one by one.' },
  { name: 'Engineering practice', text: 'Branches per story, pull requests, code review, a shared commit format, written design notes and 195 test files.' },
];

export const work = [
  {
    role: 'Quality Control Inspector, then Lathe Machinist',
    place: 'Ananda & Sons Engineering',
    period: 'March 2023 to April 2024',
    points: [
      'Inspected machined parts against technical specifications and recorded defects, then moved on to machining parts to tight tolerances.',
      'Checking work against a spec is still how I approach testing.',
    ],
  },
];

export const education = {
  degree: 'BSc in Information Systems',
  school: 'University of Colombo School of Computing (UCSC)',
  period: '2024 to 2027 (expected)',
  gpa: '3.15 / 4.00',
  courses: [
    'Object Oriented Programming',
    'Data Structures and Algorithms',
    'Database Systems',
    'Fundamentals of Software Engineering',
    'Middleware Architecture',
    'Cloud Infrastructure and Applications',
  ],
};

export const skills = [
  {
    group: 'Languages',
    items: ['TypeScript', 'JavaScript', 'Python', 'SQL', 'Java', 'PHP', 'HTML', 'CSS'],
    used: 'TypeScript in BizFlows and LifeOS, Python in TrafficTwin AI, Java in VatMatch, PHP in NexBus.',
  },
  {
    group: 'AI and machine learning',
    items: ['Object detection and tracking', 'fine-tuning', 'RF-DETR', 'ByteTrack', 'OpenCV', 'model evaluation', 'baselines', 'Gemini API', 'prompt design'],
    used: 'Vehicle counting in TrafficTwin AI. Career advice and grading in PathAI.',
  },
  {
    group: 'Frameworks and APIs',
    items: ['React', 'Next.js', 'Node.js', 'NestJS', 'Express', 'FastAPI', 'Spring Boot', 'REST APIs', 'JWT authentication', 'RabbitMQ'],
    used: 'NestJS in BizFlows, Next.js in LifeOS, FastAPI in TrafficTwin AI, Express in SwiftTrack and PathAI.',
  },
  {
    group: 'Databases',
    items: ['PostgreSQL', 'MySQL', 'MongoDB', 'SQLite', 'Prisma', 'Drizzle ORM', 'schema design', 'migrations', 'transactions'],
    used: 'PostgreSQL in BizFlows, LifeOS and VatMatch, MySQL in NexBus, MongoDB in PathAI.',
  },
  {
    group: 'Testing',
    items: ['Jest', 'Vitest', 'Playwright', 'pytest', 'unit testing', 'integration testing', 'end-to-end testing'],
    used: 'All three levels in LifeOS. Whole orders, including failures, in SwiftTrack.',
  },
  {
    group: 'Delivery and teamwork',
    items: ['Git', 'GitHub Actions', 'CI/CD', 'Docker', 'Vercel', 'Linux', 'Jira', 'Agile', 'code review'],
    used: 'GitHub Actions in LifeOS and SwiftTrack, Docker in SwiftTrack and TrafficTwin AI, Jira in BizFlows.',
  },
];
