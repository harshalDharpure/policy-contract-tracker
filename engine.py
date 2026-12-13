from datetime import date

VERSIONS = [
    {'id':'POL-2023', 'effective':'2023-01-01', 'text':'Requests are reviewed every twelve months.', 'reference':'Fictional policy v1, section 2'},
    {'id':'POL-2025', 'effective':'2025-01-01', 'text':'Requests are reviewed every six months.', 'reference':'Fictional policy v2, section 2'},
]

def applicable(as_of, versions=VERSIONS):
    day = date.fromisoformat(as_of)
    candidates = [version for version in versions if date.fromisoformat(version['effective']) <= day]
    if not candidates: return None
    return max(candidates, key=lambda version: date.fromisoformat(version['effective']))

def run(case):
    if case not in ('earlier','later'): raise ValueError('Unknown scenario')
    as_of = '2024-06-01' if case == 'earlier' else '2025-06-01'
    return {'as_of':as_of, 'applicable_version':applicable(as_of), 'comparison':{'before':VERSIONS[0]['text'], 'after':VERSIONS[1]['text']}, 'notice':'Fictional example; not legal advice.'}
