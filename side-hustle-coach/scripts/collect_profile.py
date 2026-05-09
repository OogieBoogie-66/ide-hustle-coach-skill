#!/usr/bin/env python3
"""
用户需求收集模块
收集用户副业规划的详细信息，整理为结构化画像
"""

import argparse
import json
import sys
from typing import Dict, List, Optional


def parse_args():
    parser = argparse.ArgumentParser(description='用户副业需求收集与画像整理')
    parser.add_argument('--name', type=str, help='用户称呼（可选）')
    parser.add_argument('--profession', type=str, help='当前职业')
    parser.add_argument('--work-status', type=str, choices=['fulltime', 'parttime', 'freelance', 'student', 'unemployed'], 
                        default='fulltime', help='工作状态')
    parser.add_argument('--skills', type=str, help='核心技能（逗号分隔）')
    parser.add_argument('--weekly-hours', type=int, help='每周可投入小时数')
    parser.add_argument('--available-time', type=str, choices=['morning', 'noon', 'evening', 'flexible'],
                        default='evening', help='主要可用时间段')
    parser.add_argument('--budget', type=int, help='启动资金预算（元）')
    parser.add_argument('--city', type=str, help='所在城市')
    parser.add_argument('--goal-monthly', type=int, help='目标月收入（元）')
    parser.add_argument('--goal-yearly', type=int, help='目标年收入（元）')
    parser.add_argument('--prefer变现方式', type=str, choices=['immediate', 'gradual', 'both'],
                        default='both', help='变现方式偏好')
    parser.add_argument('--interests', type=str, help='兴趣方向（逗号分隔）')
    parser.add_argument('--resources', type=str, help='特殊资源（逗号分隔）')
    parser.add_argument('--experience', type=str, choices=['none', 'some', 'experienced'],
                        default='none', help='副业经验水平')
    parser.add_argument('--output', type=str, default='profile.json', help='输出文件路径')
    return parser.parse_args()


def validate_profile(profile: Dict) -> Dict[str, List[str]]:
    """验证必填字段，返回缺失项列表"""
    missing = []
    warnings = []
    
    required_fields = {
        'profession': '当前职业',
        'skills': '核心技能',
        'weekly_hours': '每周可投入时间',
        'budget': '启动资金预算',
    }
    
    for field, label in required_fields.items():
        if field not in profile or not profile[field]:
            missing.append(label)
    
    # 可选但建议填写的警告
    if not profile.get('goal_monthly') and not profile.get('goal_yearly'):
        warnings.append('建议填写目标收入，便于更精准匹配')
    
    if not profile.get('city'):
        warnings.append('城市信息有助于匹配本地化副业机会')
    
    return {'missing': missing, 'warnings': warnings}


def generate_profile_summary(profile: Dict) -> str:
    """生成用户画像摘要"""
    lines = []
    lines.append("=" * 40)
    lines.append("用户画像摘要")
    lines.append("=" * 40)
    lines.append(f"称呼: {profile.get('name', '未设置')}")
    lines.append(f"职业: {profile.get('profession', '-')}")
    lines.append(f"工作状态: {profile.get('work_status', '-')}")
    lines.append(f"核心技能: {', '.join(profile.get('skills', []))}")
    lines.append(f"可用时间: 每周{profile.get('weekly_hours', 0)}小时")
    lines.append(f"主要时段: {profile.get('available_time', '-')}")
    lines.append(f"启动预算: {profile.get('budget', 0)}元")
    lines.append(f"目标收入: 月{profile.get('goal_monthly', '未设定')}元 / 年{profile.get('goal_yearly', '未设定')}元")
    lines.append(f"城市: {profile.get('city', '未设置')}")
    lines.append(f"变现偏好: {profile.get('prefer变现方式', '-')}")
    lines.append(f"副业经验: {profile.get('experience', '-')}")
    if profile.get('interests'):
        lines.append(f"兴趣方向: {', '.join(profile.get('interests', []))}")
    if profile.get('resources'):
        lines.append(f"特殊资源: {', '.join(profile.get('resources', []))}")
    lines.append("=" * 40)
    return "\n".join(lines)


def main():
    args = parse_args()
    
    # 构建画像字典
    profile = {
        'name': args.name or '匿名用户',
        'profession': args.profession,
        'work_status': args.work_status,
        'skills': [s.strip() for s in args.skills.split(',')] if args.skills else [],
        'weekly_hours': args.weekly_hours,
        'available_time': args.available_time,
        'budget': args.budget,
        'city': args.city,
        'goal_monthly': args.goal_monthly,
        'goal_yearly': args.goal_yearly,
        'prefer_cashout': args.prefer变现方式,
        'interests': [i.strip() for i in args.interests.split(',')] if args.interests else [],
        'resources': [r.strip() for r in args.resources.split(',')] if args.resources else [],
        'experience': args.experience,
    }
    
    # 验证完整性
    validation = validate_profile(profile)
    
    result = {
        'profile': profile,
        'validation': validation,
        'status': 'complete' if not validation['missing'] else 'incomplete'
    }
    
    # 输出摘要
    print(generate_profile_summary(profile))
    
    if validation['missing']:
        print(f"\n[警告] 缺少必填信息: {', '.join(validation['missing'])}")
    
    if validation['warnings']:
        print(f"[建议] {', '.join(validation['warnings'])}")
    
    # 保存到文件
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print(f"\n画像已保存至: {args.output}")
    print(f"状态: {result['status']}")
    
    # 输出JSON结果供后续使用
    print("\n[JSON_OUTPUT]")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
