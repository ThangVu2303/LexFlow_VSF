"""Hints used for the coverage report. A dependency is not an outbound call."""
import re

PATTERNS = {
    "ASP.NET Core": r"Microsoft\.AspNetCore|Microsoft\.NET\.Sdk\.Web|\bControllerBase\b|\bWebApplication\.CreateBuilder",
    "Entity Framework": r"EntityFrameworkCore|\bDbContext\b|\bDbSet\s*<",
    "Spring": r"org\.springframework|@RestController",
    "Django": r"\b(?:from|import) django\b", "FastAPI": r"\bfastapi\b", "Flask": r"\bflask\b",
    "Laravel": r"Illuminate\\|laravel/framework", "Rails": r"\bActiveRecord::|Rails\.application",
    "Express": r"""['"]express['"]""", "Next.js": r"""['"]next(?:/[^'"]*)?['"]""",
    "React": r"""['"]react['"]""", "NestJS": r"@nestjs/", "Prisma": r"@prisma/client|provider\s*=\s*['\"]prisma",
    "Gin": r"github.com/gin-gonic/gin", "Ktor": r"io\.ktor", "Flutter": r"package:flutter/",
}
RULES = [(name, re.compile(pattern, re.I)) for name, pattern in PATTERNS.items()]


def frameworks(files):
    seen = set()
    for source in files.values():
        for name, regex in RULES:
            if name not in seen and regex.search(source[:8192]):
                seen.add(name)
    return sorted(seen)
