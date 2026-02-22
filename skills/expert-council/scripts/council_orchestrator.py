#!/usr/bin/env python3
"""
Expert Council Orchestrator
Simple script to help manage expert council sessions
"""

import sys
import yaml
from pathlib import Path

def load_roles():
    """Load expert roles from roles.yaml"""
    roles_file = Path(__file__).parent.parent / "references" / "roles.yaml"
    with open(roles_file, 'r') as f:
        return yaml.safe_load(f)

def match_experts(task_description, roles_data):
    """Match task description to expert combination"""
    task_patterns = roles_data.get('task_patterns', {})
    
    # Simple keyword matching (in real implementation, could use NLP)
    experts_matched = []
    max_match_score = 0
    best_match = None
    
    for pattern_name, pattern_config in task_patterns.items():
        score = 0
        pattern_str = pattern_config.get('pattern', '')
        
        # Extract keywords from pattern
        keywords = pattern_str.replace('.*', '').replace('(', '').replace(')', '').split('|')
        
        for keyword in keywords:
            if keyword in task_description:
                score += 1
        
        if score > max_match_score:
            max_match_score = score
            best_match = pattern_config
    
    if best_match:
        return best_match.get('experts', []), best_match.get('rounds', 3)
    
    # Default: all experts
    return list(roles_data['experts'].keys()), 3

def main():
    if len(sys.argv) < 2:
        print("Usage: python council_orchestrator.py '<task description>'")
        print("\nExample:")
        print('  python council_orchestrator.py "分析智能秤抖音推广策略"')
        sys.exit(1)
    
    task_description = sys.argv[1]
    
    print(f"🎯 Task: {task_description}")
    print()
    
    # Load roles
    roles_data = load_roles()
    
    # Match experts
    expert_ids, rounds = match_experts(task_description, roles_data)
    
    print(f"📋 Matched Experts ({len(expert_ids)}):")
    for expert_id in expert_ids:
        expert = roles_data['experts'].get(expert_id, {})
        name = expert.get('name', expert_id)
        icon = expert.get('icon', '•')
        print(f"  {icon} {name}")
    
    print()
    print(f"🔄 Discussion Rounds: {rounds}")
    print()
    print("📝 Next Steps:")
    print("  1. Spawn sub-agents for each expert (Round 1)")
    print("  2. Collect independent analysis")
    print("  3. Orchestrate cross-examination (Round 2)")
    print("  4. Facilitate consensus building (Round 3)")
    print("  5. Synthesize final report")

if __name__ == "__main__":
    main()
