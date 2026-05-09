#!/usr/bin/env python3
"""
副业执行计划生成器
根据用户选择和画像，生成完整的日/周/月任务计划
"""

import argparse
import json
import sys
from typing import Dict, List, Optional
from datetime import datetime, timedelta


# 副业执行计划模板
PLAN_TEMPLATES = {
    "freelance_dev": {
        "name": "自由开发者接单",
        "phases": [
            {
                "phase": 1,
                "name": "启动准备期",
                "duration": "第1-2周",
                "goals": ["完成平台账号注册", "搭建作品集展示", "熟悉接单流程"],
                "daily_tasks": {
                    "weekday": [
                        "早: 完善GitHub profile（30分钟）",
                        "晚: 编写2-3个展示项目（2小时）"
                    ],
                    "weekend": [
                        "上午: 学习目标平台规则和定价策略（3小时）",
                        "下午: 整理作品集文档和截图（2小时）"
                    ]
                },
                "milestones": ["平台账号通过认证", "至少5个项目展示", "完成首单报价方案"]
            },
            {
                "phase": 2,
                "name": "低价起步期",
                "duration": "第3-6周",
                "goals": ["积累首批客户和评价", "提升交付能力", "建立口碑"],
                "daily_tasks": {
                    "weekday": [
                        "早: 查看新订单并快速响应（15分钟）",
                        "午: 处理客户沟通和问题（30分钟）",
                        "晚: 项目开发（2-3小时）"
                    ],
                    "weekend": [
                        "上午: 跟进进行中项目（4小时）",
                        "下午: 学习新技术提升效率（2小时）"
                    ]
                },
                "milestones": ["完成5单以上", "好评率95%+", "平均客单价500元+"]
            },
            {
                "phase": 3,
                "name": "稳定发展期",
                "duration": "第7-12周",
                "goals": ["稳定订单来源", "提升客单价", "建立长期客户"],
                "daily_tasks": {
                    "weekday": [
                        "早: 竞标优质订单（30分钟）",
                        "午: 客户关系维护（30分钟）",
                        "晚: 核心开发工作（3-4小时）"
                    ],
                    "weekend": [
                        "上午: 优化工作流程和模板（3小时）",
                        "下午: 自我提升和技术学习（2小时）"
                    ]
                },
                "milestones": ["月收入稳定5000+", "复购客户3个+", "建立2个长期合作"]
            }
        ],
        "skill_roadmap": [
            {"stage": 1, "name": "基础夯实", "duration": "2周", 
             "skills": ["Git协作", "代码规范", "基础部署"], "resources": ["Git官方文档", "代码整洁之道"]},
            {"stage": 2, "name": "效率提升", "duration": "3周",
             "skills": ["框架精通", "工具链优化", "模板开发"], "resources": ["Vue/React官方教程", "效率工具集"]},
            {"stage": 3, "name": "商业能力", "duration": "4周",
             "skills": ["需求分析", "项目估算", "客户沟通"], "resources": ["项目管理课程", "商务写作"]},
            {"stage": 4, "name": "规模化", "duration": "持续",
             "skills": ["团队协作", "产品思维", "被动收入设计"], "resources": ["创业者思维", "SaaS模式"]}
        ]
    },
    "tech_blog": {
        "name": "技术博客变现",
        "phases": [
            {
                "phase": 1,
                "name": "内容积累期",
                "duration": "第1-4周",
                "goals": ["确定垂直领域", "建立发布习惯", "积累首批粉丝"],
                "daily_tasks": {
                    "weekday": [
                        "早: 收集素材和选题（30分钟）",
                        "晚: 撰写或整理文章（1-2小时）"
                    ],
                    "weekend": [
                        "上午: 深度内容创作（4小时）",
                        "下午: 排版发布和互动（2小时）"
                    ]
                },
                "milestones": ["发布20篇文章", "垂直领域确定", "粉丝100+"]
            },
            {
                "phase": 2,
                "name": "影响力建设期",
                "duration": "第5-8周",
                "goals": ["提升文章质量", "扩大曝光", "尝试变现"],
                "daily_tasks": {
                    "weekday": [
                        "早: 数据分析优化（20分钟）",
                        "晚: 创作+互动（2小时）"
                    ],
                    "weekend": [
                        "上午: 高质量长文创作（5小时）",
                        "下午: 社群运营和互推（2小时）"
                    ]
                },
                "milestones": ["月阅读量1万+", "开通赞赏/付费专栏", "粉丝500+"]
            },
            {
                "phase": 3,
                "name": "变现探索期",
                "duration": "第9-12周",
                "goals": ["探索多元变现", "商业合作", "IP打造"],
                "daily_tasks": {
                    "weekday": [
                        "早: 商务邮件处理（20分钟）",
                        "午: 社群维护（30分钟）",
                        "晚: 常规创作（2小时）"
                    ],
                    "weekend": [
                        "上午: 付费内容制作（4小时）",
                        "下午: 合作洽谈和执行（3小时）"
                    ]
                },
                "milestones": ["月收入1000+", "建立个人品牌", "多个变现渠道"]
            }
        ],
        "skill_roadmap": [
            {"stage": 1, "name": "写作基础", "duration": "2周",
             "skills": ["技术写作规范", "Markdown技巧", "SEO基础"], "resources": ["写作指南", "SEO教程"]},
            {"stage": 2, "name": "内容策划", "duration": "3周",
             "skills": ["选题策略", "结构设计", "爆款分析"], "resources": ["内容营销课程", "爆款文章分析"]},
            {"stage": 3, "name": "运营增长", "duration": "4周",
             "skills": ["平台规则", "增长策略", "数据分析"], "resources": ["运营手册", "数据分析工具"]},
            {"stage": 4, "name": "变现设计", "duration": "持续",
             "skills": ["商业模式", "产品化思维", "个人IP"], "resources": ["知识付费课程", "个人品牌打造"]}
        ]
    },
    "design_service": {
        "name": "设计服务接单",
        "phases": [
            {
                "phase": 1,
                "name": "作品集打造期",
                "duration": "第1-2周",
                "goals": ["整理现有作品", "补充缺失类型", "打造在线作品集"],
                "daily_tasks": {
                    "weekday": [
                        "晚: 设计作品整理和优化（2-3小时）"
                    ],
                    "weekend": [
                        "全天: 作品集网站搭建（8小时）"
                    ]
                },
                "milestones": ["作品集网站上线", "至少15个展示作品", "熟悉2个以上接单平台"]
            },
            {
                "phase": 2,
                "name": "低价起步期",
                "duration": "第3-6周",
                "goals": ["积累客户和评价", "提升出稿速度", "建立口碑"],
                "daily_tasks": {
                    "weekday": [
                        "早: 平台刷新和竞标（20分钟）",
                        "午: 客户沟通（30分钟）",
                        "晚: 设计执行（2-3小时）"
                    ],
                    "weekend": [
                        "上午: 高强度设计工作（5小时）",
                        "下午: 客户反馈处理（2小时）"
                    ]
                },
                "milestones": ["完成10单以上", "好评率98%+", "出稿时间缩短50%"]
            },
            {
                "phase": 3,
                "name": "价值提升期",
                "duration": "第7-12周",
                "goals": ["提升客单价", "建立品牌", "拓展渠道"],
                "daily_tasks": {
                    "weekday": [
                        "早: 竞标高价值订单（20分钟）",
                        "午: 品牌内容更新（30分钟）",
                        "晚: 核心设计工作（3小时）"
                    ],
                    "weekend": [
                        "上午: 自我提升学习（3小时）",
                        "下午: 新渠道探索（3小时）"
                    ]
                },
                "milestones": ["平均客单价800+", "长期客户3个+", "多平台运营"]
            }
        ],
        "skill_roadmap": [
            {"stage": 1, "name": "技能强化", "duration": "2周",
             "skills": ["设计规范", "软件精通", "审美提升"], "resources": ["设计书籍", "灵感网站"]},
            {"stage": 2, "name": "效率提升", "duration": "3周",
             "skills": ["组件化设计", "模板系统", "快捷键熟练"], "resources": ["设计系统课程", "效率工具"]},
            {"stage": 3, "name": "商业设计", "duration": "4周",
             "skills": ["品牌策略", "营销思维", "提案技巧"], "resources": ["品牌设计课程", "商业案例分析"]},
            {"stage": 4, "name": "个人品牌", "duration": "持续",
             "skills": ["IP打造", "社群运营", "产品化服务"], "resources": ["个人品牌课程", "社群运营"]}
        ]
    },
    "ecommerce": {
        "name": "电商运营",
        "phases": [
            {
                "phase": 1,
                "name": "开店准备期",
                "duration": "第1-2周",
                "goals": ["完成开店流程", "选品调研", "基础运营学习"],
                "daily_tasks": {
                    "weekday": [
                        "晚: 市场调研和选品（2-3小时）"
                    ],
                    "weekend": [
                        "上午: 平台规则学习（4小时）",
                        "下午: 店铺基础搭建（4小时）"
                    ]
                },
                "milestones": ["店铺正式开业", "确定首批商品", "完成首单"]
            },
            {
                "phase": 2,
                "name": "冷启动期",
                "duration": "第3-8周",
                "goals": ["积累基础销量", "优化 listing", "研究推广"],
                "daily_tasks": {
                    "weekday": [
                        "早: 竞品分析（30分钟）",
                        "午: 客服处理（30分钟）",
                        "晚: 运营优化（2-3小时）"
                    ],
                    "weekend": [
                        "上午: 推广投放实操（4小时）",
                        "下午: 数据分析复盘（3小时）"
                    ]
                },
                "milestones": ["月销100单+", "DSR评分4.8+", "找到盈利商品"]
            },
            {
                "phase": 3,
                "name": "规模扩张期",
                "duration": "第9-12周",
                "goals": ["扩大优势商品", "优化供应链", "多渠道发展"],
                "daily_tasks": {
                    "weekday": [
                        "早: 数据监控（20分钟）",
                        "午: 供应链协调（30分钟）",
                        "晚: 运营维护（2-3小时）"
                    ],
                    "weekend": [
                        "上午: 新渠道开拓（4小时）",
                        "下午: 策略复盘优化（3小时）"
                    ]
                },
                "milestones": ["月销500单+", "月利润5000+", "启动第二店铺"]
            }
        ],
        "skill_roadmap": [
            {"stage": 1, "name": "平台基础", "duration": "2周",
             "skills": ["平台规则", "开店流程", "基础运营"], "resources": ["官方教程", "运营手册"]},
            {"stage": 2, "name": "选品运营", "duration": "3周",
             "skills": ["选品方法", "供应链谈判", "listing优化"], "resources": ["选品课程", "数据分析"]},
            {"stage": 3, "name": "推广投放", "duration": "4周",
             "skills": ["付费推广", "活动运营", "站外引流"], "resources": ["推广课程", "案例分析"]},
            {"stage": 4, "name": "规模化", "duration": "持续",
             "skills": ["团队管理", "财务规划", "多平台运营"], "resources": ["电商管理", "财务课程"]}
        ]
    }
}


def generate_daily_schedule(profile: Dict, plan: Dict, week_number: int) -> Dict:
    """生成周任务安排"""
    available_hours = profile.get('weekly_hours', 10)
    available_time = profile.get('available_time', 'evening')
    
    # 根据用户情况调整
    is_weekday_limited = available_time in ['morning', 'noon']
    
    daily = {
        'monday': plan['daily_tasks']['weekday'].copy(),
        'tuesday': plan['daily_tasks']['weekday'].copy(),
        'wednesday': plan['daily_tasks']['weekday'].copy(),
        'thursday': plan['daily_tasks']['weekday'].copy(),
        'friday': plan['daily_tasks']['weekday'].copy(),
        'saturday': plan['daily_tasks']['weekend'].copy(),
        'sunday': plan['daily_tasks']['weekend'].copy()
    }
    
    return daily


def format_plan_text(plan: Dict, profile: Dict) -> str:
    """格式化输出完整计划"""
    lines = []
    
    lines.append("\n" + "=" * 70)
    lines.append(f"副业执行计划: {plan['name']}")
    lines.append("=" * 70)
    
    # 基础信息
    lines.append(f"\n【用户画像】")
    lines.append(f"职业: {profile.get('profession', '-')}")
    lines.append(f"每周可用时间: {profile.get('weekly_hours', 0)}小时")
    lines.append(f"主要时段: {profile.get('available_time', '-')}")
    lines.append(f"启动预算: {profile.get('budget', 0)}元")
    
    # 阶段计划
    for phase in plan['phases']:
        lines.append(f"\n{'─' * 70}")
        lines.append(f"【第{phase['phase']}阶段】{phase['name']} ({phase['duration']})")
        lines.append(f"{'─' * 70}")
        
        lines.append("\n阶段目标:")
        for goal in phase['goals']:
            lines.append(f"  - {goal}")
        
        lines.append("\n每日任务安排:")
        lines.append("  工作日:")
        for task in phase['daily_tasks']['weekday']:
            lines.append(f"    {task}")
        lines.append("  周末:")
        for task in phase['daily_tasks']['weekend']:
            lines.append(f"    {task}")
        
        lines.append("\n里程碑:")
        for milestone in phase['milestones']:
            lines.append(f"  [{' '}] {milestone}")
    
    # 技能提升路线
    lines.append(f"\n{'─' * 70}")
    lines.append("【技能提升路线图】")
    lines.append(f"{'─' * 70}")
    
    for stage in plan['skill_roadmap']:
        lines.append(f"\n阶段{stage['stage']}: {stage['name']} ({stage['duration']})")
        lines.append("  核心技能:")
        for skill in stage['skills']:
            lines.append(f"    - {skill}")
        lines.append("  学习资源:")
        for resource in stage['resources']:
            lines.append(f"    - {resource}")
    
    # 总体时间线
    lines.append(f"\n{'─' * 70}")
    lines.append("【12周行动计划总览】")
    lines.append(f"{'─' * 70}")
    
    timeline = [
        ("第1-2周", "启动准备", "完成基础建设和首单"),
        ("第3-4周", "低价起步", "积累口碑和评价"),
        ("第5-8周", "稳定出单", "提升技能和效率"),
        ("第9-12周", "价值提升", "提高收入和建立品牌")
    ]
    
    for period, title, desc in timeline:
        lines.append(f"  {period} | {title:8} | {desc}")
    
    lines.append("\n" + "=" * 70)
    lines.append("计划已生成！请按周执行，我会持续跟踪和督导你的进度。")
    lines.append("=" * 70)
    
    return "\n".join(lines)


def generate_milestone_tracker(plan: Dict) -> Dict:
    """生成里程碑追踪器"""
    tracker = {
        "business_name": plan['name'],
        "milestones": []
    }
    
    for phase in plan['phases']:
        for milestone in phase['milestones']:
            tracker['milestones'].append({
                "phase": phase['phase'],
                "phase_name": phase['name'],
                "milestone": milestone,
                "status": "pending",
                "completed_date": None,
                "notes": ""
            })
    
    return tracker


def generate_supervision_schedule(plan: Dict) -> Dict:
    """生成督导日程"""
    schedule = {
        "daily": {
            "morning_reminder": "今日重点任务已更新，请查看",
            "evening_review": "今日完成情况回顾",
            "tips": ["注意休息，保持效率", "遇到问题及时记录", "保持学习心态"]
        },
        "weekly": {
            "day": "周日",
            "review": "本周复盘与下周计划"
        },
        "monthly": {
            "review": "月度总结与策略调整",
            "celebration": "里程碑达成庆祝"
        },
        "checkpoints": []
    }
    
    # 添加检查点
    week_count = 1
    for phase in plan['phases']:
        duration = int(phase['duration'].split('-')[1].replace('周', '')) if '-' in phase['duration'] else 4
        schedule['checkpoints'].append({
            "week": week_count,
            "type": "phase_start",
            "description": f"进入{phase['name']}"
        })
        week_count += duration
    
    return schedule


def parse_args():
    parser = argparse.ArgumentParser(description='副业执行计划生成器')
    parser.add_argument('--business', type=str, required=True, help='副业方案ID')
    parser.add_argument('--profile', type=str, required=True, help='用户画像JSON')
    parser.add_argument('--output', type=str, help='输出文件路径')
    return parser.parse_args()


def main():
    args = parse_args()
    
    # 读取用户画像
    if not args.profile.startswith('{'):
        with open(args.profile, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # 处理嵌套结构: {"profile": {...}} 或直接 {...}
            if isinstance(data, dict) and 'profile' in data:
                profile = data.get('profile', {})
            elif isinstance(data, dict):
                profile = data
            else:
                profile = {}
    else:
        profile = json.loads(args.profile)
    
    # 获取方案模板
    template = PLAN_TEMPLATES.get(args.business)
    if not template:
        print(f"错误: 未找到方案 {args.business}")
        print(f"可用方案: {', '.join(PLAN_TEMPLATES.keys())}")
        sys.exit(1)
    
    # 生成完整计划
    result = {
        "business_plan": template,
        "daily_schedule": generate_daily_schedule(profile, template['phases'][0], 1),
        "milestone_tracker": generate_milestone_tracker(template),
        "supervision_schedule": generate_supervision_schedule(template),
        "profile_summary": {
            "profession": profile.get('profession'),
            "weekly_hours": profile.get('weekly_hours'),
            "budget": profile.get('budget'),
            "goal_monthly": profile.get('goal_monthly')
        }
    }
    
    # 输出文本计划
    print(format_plan_text(template, profile))
    
    # 输出追踪器预览
    print("\n【里程碑追踪器预览】")
    for i, ms in enumerate(result['milestone_tracker']['milestones'][:6], 1):
        print(f"  {i}. [{ms['phase']}阶段] {ms['milestone']}")
    
    # 保存结果
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"\n完整计划已保存至: {args.output}")
    
    print("\n[JSON_OUTPUT]")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
