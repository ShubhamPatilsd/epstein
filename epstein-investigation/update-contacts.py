#!/usr/bin/env python3
"""Update knowledge graph with detailed contact information"""

import json

# Load existing knowledge graph
with open('knowledge-graph.json', 'r') as f:
    kg = json.load(f)

# Update Bill Richardson
kg['entities']['people']['bill-richardson'].update({
    "full_background": "Former NM Governor (2003-2011), UN Ambassador, Energy Secretary, Congressman",
    "epstein_meetings": "9+ meetings after 2008 conviction, through 2018",
    "donations_from_epstein": "$50,000 (2002, 2006 campaigns)",
    "north_korea_connection": "Led delegation to North Korea January 2013 with Eric Schmidt",
    "allegations": "Named by Virginia Giuffre in trafficking accusations",
    "investigation_priority": "HIGH - Political connections, North Korea discussions"
})

# Update Peggy Siegal
kg['entities']['people']['peggy-siegal'].update({
    "full_background": "Elite Hollywood publicist, Peggy Siegal Company (top media marketing firm)",
    "role_detail": "PR/Reputation management fixer for Epstein",
    "key_actions": [
        "2011: Organized event at Epstein mansion (guests: Prince Andrew, Stephanopoulos, Couric)",
        "Aug 6, 2010: Offered to help Epstein 're-entry into society' post-conviction",
        "Recruited Arianna Huffington to refute accusations",
        "Directed reporters to investigate Virginia Giuffre"
    ],
    "professional_fallout": "Netflix, FX dropped her in 2019 after Epstein ties exposed",
    "investigation_priority": "HIGH - PR strategy coordinator"
})

# Update Tom Pritzker
kg['entities']['people']['tom-pritzker'].update({
    "full_background": "Executive Chairman Hyatt Hotels, $32.5B family fortune (9th richest in US)",
    "family_connections": "Cousin of Illinois Gov. JB Pritzker, Obama Commerce Sec. Penny Pritzker",
    "epstein_relationship": "Described as 'like family' by Epstein in 2013",
    "correspondence": "Continued through 2019 (11 years post-conviction)",
    "allegations": "Virginia Giuffre testimony (2016) - accused under oath of sexual coercion",
    "denial": "Vehemently denies allegations",
    "investigation_priority": "CRITICAL - Financial connections, close relationship, victim testimony"
})

# Update metadata
kg['metadata']['last_updated'] = '2026-02-04'
kg['metadata']['status'] = 'Active Investigation - Phase 2'

# Add investigation threads
kg['investigation_threads'] = {
    "thread_1_contact_network": {
        "status": "active",
        "priority": "critical",
        "summary": "August 29, 2013 call list reveals coordinated network",
        "findings": [
            "Richardson: Political fixer, North Korea connections",
            "Siegal: PR/reputation management post-conviction",
            "Pritzker: Billionaire financier, 'like family', victim testimony"
        ],
        "pattern": "Three distinct roles suggest compartmentalized operation",
        "next_steps": [
            "Search for communications between these three",
            "Identify other coordinated dates",
            "Map full network structure"
        ]
    }
}

# Save updated knowledge graph
with open('knowledge-graph.json', 'w') as f:
    json.dump(kg, f, indent=2)

print("✓ Knowledge graph updated with detailed contact information")
print("✓ Investigation Thread 1 documented")
print("✓ Priority levels assigned")
