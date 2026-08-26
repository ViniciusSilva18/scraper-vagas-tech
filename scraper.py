"""
Scraper de vagas tech em Portugal — Demo com dados sintéticos.
Em produção, adapte para LinkedIn, Indeed ou InfoEmprego.
"""
import csv, json, os, random
from datetime import datetime, timedelta

TECH_COMPANIES_PT = ['Farfetch','Prozis','Blip','Mindera','Talkdesk','Unbabel','Feedzai','Critical Software','OutSystems','Aptoide']
ROLES = ['Python Developer','JavaScript Developer','Full Stack Developer','AI Engineer','DevOps Engineer','Data Scientist','React Developer','Node.js Developer','Security Engineer','Machine Learning Engineer']
LOCATIONS = ['Lisboa','Porto','Braga','Remote','Hybrid - Lisboa','Hybrid - Porto']
CONTRACTS = ['Full-time','Part-time','Freelance','Contract']

def generate_demo_jobs(n: int = 50) -> list[dict]:
    jobs = []
    for i in range(n):
        days_ago = random.randint(0, 30)
        date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        salary_min = random.choice([25000, 30000, 35000, 40000, 50000, 60000, 70000])
        jobs.append({
            'id': i + 1,
            'title': random.choice(ROLES),
            'company': random.choice(TECH_COMPANIES_PT),
            'location': random.choice(LOCATIONS),
            'contract': random.choice(CONTRACTS),
            'salary_min': salary_min,
            'salary_max': salary_min + random.randint(5000, 20000),
            'date': date,
            'url': f'https://example.com/job/{i+1}',
            'tags': random.sample(['Python','JavaScript','React','Node.js','Docker','AWS','Git','SQL','NoSQL','IA'], k=random.randint(2,5)),
        })
    return sorted(jobs, key=lambda x: x['date'], reverse=True)

def save_csv(jobs: list[dict], path: str = 'vagas.csv'):
    if not jobs: return
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=jobs[0].keys())
        writer.writeheader()
        writer.writerows(jobs)
    print(f"✅ CSV guardado: {path} ({len(jobs)} vagas)")

def save_json(jobs: list[dict], path: str = 'vagas.json'):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(jobs, f, indent=2, ensure_ascii=False)
    print(f"✅ JSON guardado: {path}")

def filter_jobs(jobs, role=None, location=None, min_salary=None):
    result = jobs[:]
    if role: result = [j for j in result if role.lower() in j['title'].lower()]
    if location: result = [j for j in result if location.lower() in j['location'].lower()]
    if min_salary: result = [j for j in result if j['salary_min'] >= min_salary]
    return result

def print_summary(jobs):
    print(f"\n📊 Total de vagas: {len(jobs)}")
    roles_count = {}
    for j in jobs:
        roles_count[j['title']] = roles_count.get(j['title'], 0) + 1
    top5 = sorted(roles_count.items(), key=lambda x: x[1], reverse=True)[:5]
    print("\n🔝 Top 5 cargos mais procurados:")
    for role, count in top5:
        print(f"  {role}: {count} vagas")

if __name__ == '__main__':
    print("🔍 VibeScraper — Vagas Tech Portugal")
    print("="*40)
    jobs = generate_demo_jobs(100)
    print_summary(jobs)
    save_csv(jobs)
    save_json(jobs)
    print("\n🎯 Filtro: Python + Lisboa + min €40k")
    filtered = filter_jobs(jobs, role='Python', location='Lisboa', min_salary=40000)
    print(f"  Encontradas: {len(filtered)} vagas")
    for j in filtered[:3]:
        print(f"  - {j['title']} @ {j['company']} | {j['location']} | €{j['salary_min']}-{j['salary_max']}")
