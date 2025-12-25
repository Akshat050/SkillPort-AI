"""
SkillPort AI - Comprehensive Skills Database

This module contains a comprehensive categorized database of technical and soft skills
used for resume parsing and skills extraction.
"""

SKILLS_DATABASE = {
    "programming_languages": [
        # Popular Languages
        "Python",
        "Java",
        "JavaScript",
        "TypeScript",
        "C",
        "C++",
        "C#",
        "Go",
        "Golang",
        "Ruby",
        "PHP",
        "Swift",
        "Kotlin",
        "Rust",
        "Scala",
        "R",
        "MATLAB",
        "Perl",
        "Dart",
        "Elixir",
        "Haskell",
        "Julia",
        "Objective-C",
        "Groovy",
        "Lua",
        "Shell",
        "Bash",
        "PowerShell",
        "VBA",
        "Assembly",
        "Fortran",
        "COBOL",
        "Clojure",
        "F#",
        "Erlang",
        "OCaml",
        "Scheme",
        "Racket",
        "Lisp",
        "Prolog",
    ],

    "frameworks_libraries": [
        # Frontend Frameworks
        "React",
        "React.js",
        "ReactJS",
        "Angular",
        "AngularJS",
        "Vue",
        "Vue.js",
        "Svelte",
        "Next.js",
        "Nuxt.js",
        "Gatsby",
        "Remix",
        "Solid.js",
        "Preact",
        "Ember.js",
        "Backbone.js",

        # Backend Frameworks
        "Node.js",
        "Express",
        "Express.js",
        "Django",
        "Flask",
        "FastAPI",
        "Spring Boot",
        "Spring Framework",
        "ASP.NET",
        "ASP.NET Core",
        ".NET Core",
        "Laravel",
        "Ruby on Rails",
        "Rails",
        "Symfony",
        "CodeIgniter",
        "NestJS",
        "Koa",
        "Hapi.js",
        "Gin",
        "Echo",
        "Fiber",

        # Mobile Frameworks
        "React Native",
        "Flutter",
        "Ionic",
        "Xamarin",
        "SwiftUI",
        "UIKit",
        "Jetpack Compose",

        # AI/ML Frameworks
        "TensorFlow",
        "PyTorch",
        "Keras",
        "Scikit-learn",
        "XGBoost",
        "LightGBM",
        "CatBoost",
        "Pandas",
        "NumPy",
        "SciPy",
        "Matplotlib",
        "Seaborn",
        "Plotly",
        "OpenCV",
        "NLTK",
        "spaCy",
        "Hugging Face",
        "Transformers",
        "LangChain",

        # Testing Frameworks
        "Jest",
        "Mocha",
        "Chai",
        "Jasmine",
        "Pytest",
        "JUnit",
        "TestNG",
        "Selenium",
        "Cypress",
        "Playwright",
        "Puppeteer",

        # Other Libraries
        "jQuery",
        "Bootstrap",
        "Tailwind CSS",
        "Material-UI",
        "Ant Design",
        "Chakra UI",
        "Redux",
        "MobX",
        "RxJS",
        "Lodash",
        "Axios",
        "GraphQL",
        "Apollo",
        "Socket.io",
        "Three.js",
        "D3.js",
    ],

    "databases": [
        # Relational Databases
        "MySQL",
        "PostgreSQL",
        "Oracle",
        "Oracle Database",
        "SQL Server",
        "Microsoft SQL Server",
        "SQLite",
        "MariaDB",
        "Amazon Aurora",
        "Amazon RDS",
        "Google Cloud SQL",
        "Azure SQL Database",

        # NoSQL Databases
        "MongoDB",
        "Redis",
        "Cassandra",
        "Apache Cassandra",
        "DynamoDB",
        "Amazon DynamoDB",
        "Couchbase",
        "CouchDB",
        "Neo4j",
        "ArangoDB",
        "RethinkDB",
        "RavenDB",

        # Cloud/Managed Databases
        "Firebase",
        "Firestore",
        "Supabase",
        "PlanetScale",
        "Fauna",

        # Search & Analytics
        "Elasticsearch",
        "Apache Solr",
        "Splunk",
        "ClickHouse",
        "TimescaleDB",
        "InfluxDB",

        # In-Memory Databases
        "Memcached",
        "Hazelcast",

        # Graph Databases
        "Amazon Neptune",
        "JanusGraph",
        "OrientDB",
    ],

    "cloud_platforms": [
        # Major Cloud Providers
        "AWS",
        "Amazon Web Services",
        "Azure",
        "Microsoft Azure",
        "Google Cloud",
        "Google Cloud Platform",
        "GCP",

        # Cloud Services
        "AWS Lambda",
        "AWS EC2",
        "AWS S3",
        "AWS RDS",
        "AWS ECS",
        "AWS EKS",
        "Azure Functions",
        "Azure DevOps",
        "Google Compute Engine",
        "Google App Engine",
        "Google Cloud Functions",

        # Platform as a Service
        "Heroku",
        "DigitalOcean",
        "Linode",
        "Vultr",
        "Vercel",
        "Netlify",
        "Railway",
        "Render",
        "Fly.io",

        # Other Cloud Providers
        "IBM Cloud",
        "Oracle Cloud",
        "Alibaba Cloud",
        "Tencent Cloud",
        "Cloudflare",
        "Cloudflare Workers",
        "Supabase",
        "PlanetScale",
    ],

    "devops_tools": [
        # Version Control
        "Git",
        "GitHub",
        "GitLab",
        "Bitbucket",
        "SVN",
        "Mercurial",

        # CI/CD
        "Jenkins",
        "GitLab CI",
        "GitLab CI/CD",
        "GitHub Actions",
        "CircleCI",
        "Travis CI",
        "Azure Pipelines",
        "AWS CodePipeline",
        "TeamCity",
        "Bamboo",
        "ArgoCD",
        "Spinnaker",

        # Containerization & Orchestration
        "Docker",
        "Kubernetes",
        "K8s",
        "Docker Compose",
        "Docker Swarm",
        "Podman",
        "Helm",
        "Rancher",
        "OpenShift",

        # Infrastructure as Code
        "Terraform",
        "Ansible",
        "Chef",
        "Puppet",
        "SaltStack",
        "Vagrant",
        "Pulumi",
        "CloudFormation",
        "AWS CDK",

        # Monitoring & Logging
        "Prometheus",
        "Grafana",
        "Datadog",
        "New Relic",
        "Splunk",
        "ELK Stack",
        "Elasticsearch",
        "Logstash",
        "Kibana",
        "Sentry",
        "PagerDuty",
        "CloudWatch",

        # Build Tools
        "Maven",
        "Gradle",
        "Webpack",
        "Vite",
        "Rollup",
        "Parcel",
        "npm",
        "yarn",
        "pnpm",

        # Service Mesh & API Gateway
        "Istio",
        "Linkerd",
        "Consul",
        "Kong",
        "Nginx",
        "Apache",
        "HAProxy",
    ],

    "soft_skills": [
        # Leadership & Management
        "Leadership",
        "Team Leadership",
        "Project Management",
        "Product Management",
        "Stakeholder Management",
        "Change Management",
        "Strategic Planning",
        "Decision Making",
        "Mentoring",
        "Coaching",

        # Communication
        "Communication",
        "Written Communication",
        "Verbal Communication",
        "Presentation Skills",
        "Public Speaking",
        "Technical Writing",
        "Documentation",
        "Cross-functional Collaboration",
        "Client Relations",

        # Problem Solving & Analysis
        "Problem Solving",
        "Critical Thinking",
        "Analytical Skills",
        "Research",
        "Data Analysis",
        "Debugging",
        "Troubleshooting",
        "Root Cause Analysis",

        # Teamwork & Collaboration
        "Teamwork",
        "Collaboration",
        "Cross-team Collaboration",
        "Remote Collaboration",
        "Conflict Resolution",
        "Negotiation",

        # Methodologies
        "Agile",
        "Scrum",
        "Kanban",
        "Lean",
        "Six Sigma",
        "Waterfall",
        "DevOps Culture",

        # Personal Attributes
        "Time Management",
        "Adaptability",
        "Flexibility",
        "Creativity",
        "Innovation",
        "Attention to Detail",
        "Self-Motivation",
        "Work Ethic",
        "Continuous Learning",
        "Growth Mindset",
    ],

    "certifications": [
        # AWS Certifications
        "AWS Certified Solutions Architect",
        "AWS Certified Developer",
        "AWS Certified SysOps Administrator",
        "AWS Certified DevOps Engineer",
        "AWS Certified Cloud Practitioner",
        "AWS Certified Security Specialty",
        "AWS Certified Advanced Networking",
        "AWS Certified Data Analytics",
        "AWS Certified Machine Learning",

        # Azure Certifications
        "Azure Fundamentals",
        "Azure Administrator",
        "Azure Developer",
        "Azure Solutions Architect",
        "Azure DevOps Engineer",
        "Azure Security Engineer",
        "Azure Data Engineer",
        "Azure AI Engineer",

        # Google Cloud Certifications
        "Google Cloud Certified Associate",
        "Google Cloud Certified Professional",
        "GCP Professional Cloud Architect",
        "GCP Professional Data Engineer",
        "GCP Professional DevOps Engineer",

        # Project Management
        "PMP",
        "Project Management Professional",
        "PRINCE2",
        "Certified ScrumMaster",
        "CSM",
        "Professional Scrum Master",
        "PSM",
        "Certified Product Owner",
        "SAFe Agilist",

        # Security Certifications
        "CISSP",
        "Certified Information Systems Security Professional",
        "CEH",
        "Certified Ethical Hacker",
        "CompTIA Security+",
        "CISM",
        "CISA",

        # IT Service Management
        "ITIL Foundation",
        "ITIL Expert",
        "ITIL Master",

        # Data & Analytics
        "Certified Analytics Professional",
        "Google Data Analytics",
        "Microsoft Certified Data Analyst",
        "Tableau Certified",

        # Finance & Business
        "CPA",
        "Certified Public Accountant",
        "CFA",
        "Chartered Financial Analyst",
        "MBA",
        "Six Sigma Black Belt",
        "Six Sigma Green Belt",
        "Lean Six Sigma",

        # Development & Engineering
        "Oracle Certified Professional",
        "Microsoft Certified Solutions Developer",
        "Red Hat Certified Engineer",
        "RHCE",
        "Cisco Certified Network Associate",
        "CCNA",
        "CCNP",

        # Kubernetes & Cloud Native
        "Certified Kubernetes Administrator",
        "CKA",
        "Certified Kubernetes Application Developer",
        "CKAD",
    ],

    "specializations": [
        # Software Engineering
        "Full Stack Development",
        "Frontend Development",
        "Backend Development",
        "Mobile Development",
        "Web Development",
        "Software Architecture",
        "System Design",
        "Microservices",
        "API Development",
        "RESTful APIs",
        "GraphQL APIs",

        # Data & AI
        "Machine Learning",
        "Deep Learning",
        "Natural Language Processing",
        "NLP",
        "Computer Vision",
        "Data Science",
        "Data Engineering",
        "Data Analytics",
        "Business Intelligence",
        "Big Data",
        "ETL",
        "Data Warehousing",
        "Artificial Intelligence",
        "AI",

        # Security & Compliance
        "Cybersecurity",
        "Application Security",
        "Network Security",
        "Cloud Security",
        "Penetration Testing",
        "Security Auditing",
        "Compliance",
        "GDPR",
        "HIPAA",
        "SOC 2",

        # DevOps & SRE
        "Site Reliability Engineering",
        "SRE",
        "Platform Engineering",
        "Infrastructure Engineering",
        "Release Management",
        "Automation",
        "Performance Optimization",

        # Blockchain & Emerging Tech
        "Blockchain",
        "Smart Contracts",
        "Web3",
        "Cryptocurrency",
        "IoT",
        "Internet of Things",
        "AR/VR",
        "Augmented Reality",
        "Virtual Reality",

        # Business & Product
        "Product Strategy",
        "Product Development",
        "Business Analysis",
        "Requirements Gathering",
        "User Experience",
        "UX Design",
        "UI Design",
        "User Research",
    ],
}


# Helper function to get all skills as a flat list
def get_all_skills():
    """
    Returns all skills from all categories as a flat list.

    Returns:
        list: A list of all skills across all categories
    """
    all_skills = []
    for category, skills in SKILLS_DATABASE.items():
        all_skills.extend(skills)
    return all_skills


# Helper function to get skills by category
def get_skills_by_category(category):
    """
    Returns skills for a specific category.

    Args:
        category (str): The category name

    Returns:
        list: A list of skills in the specified category, or empty list if category not found
    """
    return SKILLS_DATABASE.get(category, [])


# Helper function to search for a skill across all categories
def find_skill_category(skill):
    """
    Finds which category a skill belongs to.

    Args:
        skill (str): The skill to search for

    Returns:
        str or None: The category name if found, None otherwise
    """
    skill_lower = skill.lower()
    for category, skills in SKILLS_DATABASE.items():
        if any(s.lower() == skill_lower for s in skills):
            return category
    return None


# Statistics
TOTAL_SKILLS = sum(len(skills) for skills in SKILLS_DATABASE.values())

if __name__ == "__main__":
    # Display statistics
    print("SkillPort AI - Skills Database Statistics")
    print("=" * 50)
    print(f"Total Skills: {TOTAL_SKILLS}")
    print("\nSkills per Category:")
    for category, skills in SKILLS_DATABASE.items():
        print(f"  {category.replace('_', ' ').title()}: {len(skills)}")
