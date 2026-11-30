from pathlib import Path
from shutil import copy2

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = ROOT / "output" / "pdf"
PUBLIC_DIR = ROOT / "public"


def link(url):
    visible = url.replace("https://", "").rstrip("/")
    return f'<link href="{url}" color="#1F4E79"><u>{visible}</u></link>'


def project(styles, name, stack, bullets, github, deploy, subtitle, labels):
    elements = [
        Paragraph(f"<b>{name}</b> <font color='#4A4A4A'>| {stack}</font>", styles["ProjectTitle"]),
    ]
    if subtitle:
        elements.append(Paragraph(subtitle, styles["ProjectMeta"]))
    elements.extend(Paragraph(f"- {bullet}", styles["ProjectBody"]) for bullet in bullets)

    links = []
    if github:
        links.append(f"<b>{labels['github']}:</b> {link(github)}")
    if deploy:
        links.append(f"<b>{labels['deploy']}:</b> {link(deploy)}")
    if links:
        elements.append(Paragraph(" &nbsp;&nbsp;|&nbsp;&nbsp; ".join(links), styles["Links"]))
    elements.append(Spacer(1, 2))
    return KeepTogether(elements)


def make_styles():
    base = getSampleStyleSheet()
    return {
        "Name": ParagraphStyle(
            "Name",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=20.5,
            leading=22,
            textColor=colors.black,
            alignment=TA_CENTER,
            spaceAfter=1,
        ),
        "Role": ParagraphStyle(
            "Role",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=9.8,
            leading=11,
            textColor=colors.HexColor("#1F1F1F"),
            alignment=TA_CENTER,
            spaceAfter=2,
        ),
        "Contact": ParagraphStyle(
            "Contact",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.5,
            leading=10,
            textColor=colors.HexColor("#303030"),
            alignment=TA_CENTER,
            spaceAfter=3,
        ),
        "Section": ParagraphStyle(
            "Section",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=11.5,
            textColor=colors.black,
            spaceBefore=0,
            spaceAfter=0,
            keepWithNext=True,
        ),
        "Body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.1,
            leading=10.8,
            textColor=colors.HexColor("#202020"),
            spaceAfter=1,
        ),
        "Skill": ParagraphStyle(
            "Skill",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8.8,
            leading=10.3,
            textColor=colors.HexColor("#202020"),
            spaceAfter=0.5,
        ),
        "ProjectTitle": ParagraphStyle(
            "ProjectTitle",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.2,
            leading=10.7,
            textColor=colors.black,
            spaceBefore=1,
            spaceAfter=0.5,
            keepWithNext=True,
        ),
        "ProjectBody": ParagraphStyle(
            "ProjectBody",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8.75,
            leading=10.3,
            leftIndent=8,
            firstLineIndent=-7,
            textColor=colors.HexColor("#202020"),
            spaceAfter=0.3,
        ),
        "ProjectMeta": ParagraphStyle(
            "ProjectMeta",
            parent=base["BodyText"],
            fontName="Helvetica-Oblique",
            fontSize=8.3,
            leading=9.6,
            textColor=colors.HexColor("#404040"),
            spaceAfter=0.5,
        ),
        "Links": ParagraphStyle(
            "Links",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=7.4,
            leading=8.8,
            textColor=colors.HexColor("#4A4A4A"),
            spaceAfter=0,
        ),
    }


CONTENT = {
    "pt": {
        "filename": "Curriculo_ATS_Ezequiel_Borges_PT.pdf",
        "public_filename": "EzequielBorges_portugueseCV.pdf",
        "title": "Currículo Ezequiel David Borges",
        "subject": "Currículo profissional para oportunidades em desenvolvimento Full Stack",
        "role": "DESENVOLVEDOR FULL STACK",
        "summary_title": "RESUMO PROFISSIONAL",
        "summary": (
            "Desenvolvedor Full Stack com experiência em aplicações web e mobile com React e TypeScript. "
            "Desenvolve APIs em Java/Spring Boot, C#/.NET, Node.js e Python, com autenticação, "
            "persistência, comunicação em tempo real, testes automatizados e deploy."
        ),
        "skills_title": "COMPETÊNCIAS TÉCNICAS",
        "skills": [
            ("Linguagens", "TypeScript, JavaScript, Java, C#, Python, HTML, CSS"),
            ("Frontend e mobile", "React, Next.js, React Native, Vite, Tailwind CSS, Framer Motion"),
            ("Backend", "Spring Boot, ASP.NET Core, Node.js, Express.js, FastAPI, WebSocket, SignalR"),
            ("Banco de dados", "PostgreSQL, MongoDB, Supabase, IndexedDB"),
            ("Testes e ferramentas", "JUnit 5, xUnit, Vitest, GitHub Actions, Docker, Git, Vercel, Render, Gemini API"),
        ],
        "projects_title": "PROJETOS TÉCNICOS",
        "education_title": "FORMAÇÃO",
        "education": "<b>Faculdade Senac - Análise e Desenvolvimento de Sistemas</b> | Junho 2024 - Dezembro 2026 | Em andamento, 5º período",
        "languages_title": "IDIOMAS",
        "languages": "<b>Inglês</b> - Avançado",
        "labels": {"github": "GitHub", "deploy": "Deploy"},
        "projects": [
            (
                "Altura",
                "React, TypeScript, Java, Spring Boot, PostgreSQL",
                [
                    "Desenvolveu em equipe uma plataforma do Senac que usa métricas de tração para aproximar startups e investidores, com filtros de rodadas e negociação via WebSocket.",
                ],
                "https://github.com/kiellzz/altura",
                "https://altura-ruby.vercel.app/",
                None,
            ),
            (
                "WORST",
                "Next.js, TypeScript, C#, ASP.NET Core, SignalR, Gemini API",
                [
                    "Desenvolveu um jogo multiplayer para até oito pessoas, com salas privadas, placares via SignalR e Gemini API para avaliar respostas e desenhos.",
                ],
                None,
                "https://worst.vercel.app/",
                None,
            ),
            (
                "Restaurant Flow System",
                "React Native, React, TypeScript, Node.js, MongoDB, WebSocket",
                [
                    "Desenvolveu cardápio digital, carrinho, pagamento via Pix e painel administrativo com atualizações de pedidos em tempo real via WebSocket.",
                ],
                "https://github.com/kiellzz/restaurant-flow-system",
                "https://kiellzz.github.io/restaurant-flow-system/",
                None,
            ),
            (
                "GoalReign",
                "TypeScript, Vite, IndexedDB, Vitest",
                [
                    "Criou um simulador de gestão de futebol com temporadas, táticas, transferências, partidas interativas ou simuladas e salvamento local via IndexedDB.",
                ],
                None,
                "https://goalreign.vercel.app/",
                None,
            ),
            (
                "JoinClubs",
                "Next.js, React, TypeScript, Supabase, Tailwind CSS",
                [
                    "Construiu uma plataforma que conecta jogadores e clubes do EA SPORTS FC por posições e preferências, com controle de visibilidade de contatos via Supabase.",
                ],
                "https://github.com/kiellzz/joinclubs-showcase",
                "https://joinclubs.vercel.app/",
                None,
            ),
            (
                "EZSaldo",
                "Node.js, Express.js, MongoDB, Python, FastAPI, pandas, Docker",
                [
                    "Desenvolveu aplicação com autenticação JWT, dashboards e relatórios PDF. Criou um serviço em Python para detectar gastos atípicos por IQR e projetar saldos.",
                ],
                "https://github.com/kiellzz/financial-tracker",
                "https://financial-tracker-1ky7.vercel.app/login.html",
                None,
            ),
            (
                "Projeto Rotação de Cultura",
                "HTML, CSS, JavaScript",
                [
                    "Desenvolveu em equipe uma plataforma de planejamento agrícola baseada em resultados de quantum annealing, com revisão de código e Kanban no Taiga.",
                ],
                "https://github.com/gislanysa/projeto-rotacao-cultura",
                None,
                "Residência Porto Digital: Faculdade Senac × Accenture | 2025",
            ),
            (
                "Slowed + Reverb Maker",
                "Node.js, Express.js, JavaScript, FFmpeg, Multer",
                [
                    "Implementou processamento de áudio com FFmpeg, progresso de upload via XMLHttpRequest, prévia com Web Audio API e limpeza automática dos arquivos.",
                ],
                "https://github.com/kiellzz/slowed-reverb-maker",
                "https://slowed-reverb-maker.onrender.com/",
                None,
            ),
        ],
    },
    "en": {
        "filename": "Ezequiel_Borges_ATS_Resume_EN.pdf",
        "public_filename": "EzequielBorges_englishCV.pdf",
        "title": "Ezequiel David Borges Resume",
        "subject": "Professional resume for Full Stack development opportunities",
        "role": "FULL STACK DEVELOPER",
        "summary_title": "PROFESSIONAL SUMMARY",
        "summary": (
            "Full Stack Developer with experience building web and mobile applications with React and TypeScript. "
            "Develops APIs in Java/Spring Boot, C#/.NET, Node.js, and Python, with authentication, data persistence, "
            "real-time communication, automated testing, and deployment."
        ),
        "skills_title": "TECHNICAL SKILLS",
        "skills": [
            ("Languages", "TypeScript, JavaScript, Java, C#, Python, HTML, CSS"),
            ("Frontend and mobile", "React, Next.js, React Native, Vite, Tailwind CSS, Framer Motion"),
            ("Backend", "Spring Boot, ASP.NET Core, Node.js, Express.js, FastAPI, WebSocket, SignalR"),
            ("Databases", "PostgreSQL, MongoDB, Supabase, IndexedDB"),
            ("Testing and tools", "JUnit 5, xUnit, Vitest, GitHub Actions, Docker, Git, Vercel, Render, Gemini API"),
        ],
        "projects_title": "TECHNICAL PROJECTS",
        "education_title": "EDUCATION",
        "education": "<b>Faculdade Senac - Systems Analysis and Development</b> | June 2024 - December 2026 | In progress, 5th semester",
        "languages_title": "LANGUAGES",
        "languages": "<b>English</b> - Advanced | <b>Portuguese</b> - Native",
        "labels": {"github": "GitHub", "deploy": "Live"},
        "projects": [
            (
                "Altura",
                "React, TypeScript, Java, Spring Boot, PostgreSQL",
                [
                    "Co-developed a Senac capstone platform that matches startups with investors using traction metrics, with funding round filters and negotiation via WebSocket.",
                ],
                "https://github.com/kiellzz/altura",
                "https://altura-ruby.vercel.app/",
                None,
            ),
            (
                "WORST",
                "Next.js, TypeScript, C#, ASP.NET Core, SignalR, Gemini API",
                [
                    "Built a multiplayer party game for up to eight players, with private rooms, live scores via SignalR, and Gemini API judging for answers and drawings.",
                ],
                None,
                "https://worst.vercel.app/",
                None,
            ),
            (
                "Restaurant Flow System",
                "React Native, React, TypeScript, Node.js, MongoDB, WebSocket",
                [
                    "Developed a digital menu, shopping cart, Pix payments, and an admin dashboard with real-time order updates over WebSocket.",
                ],
                "https://github.com/kiellzz/restaurant-flow-system",
                "https://kiellzz.github.io/restaurant-flow-system/",
                None,
            ),
            (
                "GoalReign",
                "TypeScript, Vite, IndexedDB, Vitest",
                [
                    "Built a football management simulator with seasons, tactics, transfers, interactive or simulated matches, and local career saves via IndexedDB.",
                ],
                None,
                "https://goalreign.vercel.app/",
                None,
            ),
            (
                "JoinClubs",
                "Next.js, React, TypeScript, Supabase, Tailwind CSS",
                [
                    "Built a platform that matches EA SPORTS FC players and clubs by position and preferences, with contact visibility controls backed by Supabase.",
                ],
                "https://github.com/kiellzz/joinclubs-showcase",
                "https://joinclubs.vercel.app/",
                None,
            ),
            (
                "EZSaldo",
                "Node.js, Express.js, MongoDB, Python, FastAPI, pandas, Docker",
                [
                    "Developed a financial app with JWT authentication, dashboards, and PDF reports, plus a Python service for IQR-based expense detection and balance forecasts.",
                ],
                "https://github.com/kiellzz/financial-tracker",
                "https://financial-tracker-1ky7.vercel.app/login.html",
                None,
            ),
            (
                "Crop Rotation Project",
                "HTML, CSS, JavaScript",
                [
                    "Co-developed a crop planning platform based on quantum annealing results, with GitHub code reviews and a Kanban workflow in Taiga.",
                ],
                "https://github.com/gislanysa/projeto-rotacao-cultura",
                None,
                "Porto Digital Technology Residency: Faculdade Senac × Accenture | 2025",
            ),
            (
                "Slowed + Reverb Maker",
                "Node.js, Express.js, JavaScript, FFmpeg, Multer",
                [
                    "Implemented FFmpeg audio processing, XMLHttpRequest upload progress, Web Audio API previews, and automatic file cleanup.",
                ],
                "https://github.com/kiellzz/slowed-reverb-maker",
                "https://slowed-reverb-maker.onrender.com/",
                None,
            ),
        ],
    },
}


def build_resume(language):
    content = CONTENT[language]
    styles = make_styles()
    output = OUTPUT_DIR / content["filename"]
    output.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(output),
        pagesize=A4,
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=9 * mm,
        bottomMargin=9 * mm,
        title=content["title"],
        author="Ezequiel David Borges",
        subject=content["subject"],
        keywords="Full Stack Developer, React, TypeScript, Next.js, Java, Spring Boot, C#, ASP.NET Core, SignalR, Node.js, Python, PostgreSQL, MongoDB, Docker",
    )

    story = [
        Paragraph("Ezequiel David Borges", styles["Name"]),
        Paragraph(content["role"], styles["Role"]),
        Paragraph(
            "Recife, PE | +55 81 98748-5884 | ezequielborgesdev@gmail.com<br/>"
            f"{link('https://linkedin.com/in/ezequielborgesdev')} | {link('https://github.com/kiellzz')}",
            styles["Contact"],
        ),
        Paragraph(content["summary_title"], styles["Section"]),
        Spacer(1, 1.5),
        Paragraph(content["summary"], styles["Body"]),
        Spacer(1, 4),
        Paragraph(content["skills_title"], styles["Section"]),
        Spacer(1, 1.5),
    ]

    for label, values in content["skills"]:
        story.append(Paragraph(f"<b>{label}:</b> {values}", styles["Skill"]))

    story.extend([Spacer(1, 4), Paragraph(content["projects_title"], styles["Section"]), Spacer(1, 1.5)])

    for item in content["projects"]:
        story.append(project(styles, *item, content["labels"]))

    story.extend(
        [
            Spacer(1, 4),
            Paragraph(content["education_title"], styles["Section"]),
            Spacer(1, 1.5),
            Paragraph(content["education"], styles["Body"]),
            Spacer(1, 4),
            Paragraph(content["languages_title"], styles["Section"]),
            Spacer(1, 1.5),
            Paragraph(content["languages"], styles["Body"]),
        ]
    )

    doc.build(story)
    public_output = PUBLIC_DIR / content["public_filename"]
    copy2(output, public_output)
    return output, public_output


def build():
    for language in ("pt", "en"):
        output, public_output = build_resume(language)
        print(output)
        print(public_output)


if __name__ == "__main__":
    build()
