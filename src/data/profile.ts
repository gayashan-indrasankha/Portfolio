// Everything about you lives here. Edit this file to update the home page, header and footer.

export const profile = {
  name: 'Gayashan Indrasankha',
  location: 'Kadawatha, Sri Lanka',
  intro:
    'I’m a final-year Information Systems undergraduate at UCSC, looking for a software engineering internship. I work mainly in TypeScript, Node.js and SQL, and I’ve built and shipped a production web app on my own.',
  metaDescription:
    'Final-year Information Systems undergraduate at UCSC, Sri Lanka, looking for a software engineering internship. TypeScript, Node.js and SQL projects with source code and test results.',
  email: 'gayashanindrasankha@gmail.com',
  cv: '/Gayashan-Indrasankha-CV.pdf',
  github: 'https://github.com/gayashan-indrasankha',
  linkedin: 'https://www.linkedin.com/in/gayashan-indrasankha/',
  // Shown under the intro. Keep it current, or set it to '' to hide it.
  availability: 'Available from January 2027, for 6 months',
};

export const facts = [
  { label: 'Studying', value: 'BSc Information Systems, UCSC, graduating 2027' },
  { label: 'Working on', value: 'BizFlows, an industry project mentored by FactN Software' },
  { label: 'Before software', value: 'A year in quality control and machining' },
];

export const experience = [
  {
    role: 'Software Engineering Team Member',
    place: 'BizFlows, UCSC industry project',
    note: 'Mentored by a Senior Software Engineer at FactN Software',
    period: 'July 2025 to present',
    points: [
      'Building a workflow automation platform in a five-person team of developers, QA and a business analyst. We work through Jira, pull requests and code review.',
      'Built sign-in with JWT and refresh-token rotation, role-based access control and audit logging in NestJS, covered by Jest unit and end-to-end tests.',
      'Built core parts of the visual workflow builder and the versioned library of steps it uses.',
    ],
    tools: 'TypeScript, Next.js, NestJS, PostgreSQL, Prisma, Docker, Jest',
    link: { label: 'Read about BizFlows', href: '/projects/bizflows' },
  },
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
    items: ['TypeScript', 'JavaScript', 'SQL', 'PHP', 'Java', 'Python', 'HTML', 'CSS'],
    used: 'TypeScript in LifeOS and BizFlows, PHP in NexBus, Java in VatMatch, Python in TrafficTwin AI.',
  },
  {
    group: 'Frameworks and APIs',
    items: ['Node.js', 'React', 'Next.js', 'Express', 'NestJS', 'REST APIs', 'JWT authentication', 'RabbitMQ'],
    used: 'Next.js in LifeOS, NestJS in BizFlows, Express and RabbitMQ in SwiftTrack.',
  },
  {
    group: 'Databases',
    items: ['PostgreSQL', 'MySQL', 'MongoDB', 'SQLite', 'Prisma', 'Drizzle ORM', 'schema design', 'migrations', 'transactions'],
    used: 'PostgreSQL in LifeOS, SwiftTrack and VatMatch. MySQL in NexBus.',
  },
  {
    group: 'Testing',
    items: ['Jest', 'Vitest', 'Playwright', 'unit testing', 'integration testing', 'end-to-end testing', 'test plans'],
    used: 'All three levels in LifeOS. End-to-end suite in SwiftTrack.',
  },
  {
    group: 'Delivery and tools',
    items: ['Git', 'GitHub Actions', 'CI/CD', 'Docker', 'Vercel', 'Linux', 'Jira', 'Agile'],
    used: 'GitHub Actions and Vercel in LifeOS, Docker in SwiftTrack, Jira in BizFlows.',
  },
  {
    group: 'Foundations',
    items: ['Object-oriented programming', 'SOLID', 'MVC', 'API Gateway', 'Saga pattern', 'data structures and algorithms'],
    used: 'Object-oriented MVC in NexBus. API Gateway and Saga in SwiftTrack.',
  },
];
