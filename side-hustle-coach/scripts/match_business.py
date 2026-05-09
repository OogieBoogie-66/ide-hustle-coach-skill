#!/usr/bin/env python3
"""
智能副业匹配算法
根据用户画像从副业数据库中匹配最优方案
"""

import argparse
import json
import os
import sys
from typing import Dict, List, Tuple
from dataclasses import dataclass


@dataclass
class BusinessOption:
    """副业方案数据结构"""
    id: str
    name: str
    category: str
    description: str
    core_skills: List[str]
    skill_weight: Dict[str, float]  # 技能权重
    time_requirement: int  # 每周最低小时数
    time_flexibility: str  # 时间灵活性
    budget_min: int  # 最低启动资金
    budget_typical: int  # 典型启动资金
    income_conservative: int  # 保守月收入
    income_moderate: int  # 中等月收入
    income_optimistic: int  # 乐观月收入
    cashout_speed: str  # 变现速度: immediate/gradual
    city_relevance: str  # 城市相关性: high/medium/low
    difficulty: str  # 难度: beginner/intermediate/advanced
    key_success: List[str]  # 关键成功要素
    common_challenges: List[str]  # 常见难点
    recommended_skills: List[str]  # 建议提升的技能


# 副业数据库
BUSINESS_DATABASE: List[BusinessOption] = [
    BusinessOption(
        id="freelance_dev",
        name="自由开发者接单",
        category="技能变现",
        description="利用编程技能在平台接单，为客户开发网站、小程序、APP等",
        core_skills=["Python", "JavaScript", "React", "Vue", "Node.js", "Java", "小程序开发"],
        skill_weight={"Python": 0.8, "JavaScript": 0.9, "React": 0.7, "Vue": 0.7, "Node.js": 0.8},
        time_requirement=10,
        time_flexibility="flexible",
        budget_min=500,
        budget_typical=2000,
        income_conservative=2000,
        income_moderate=8000,
        income_optimistic=20000,
        cashout_speed="immediate",
        city_relevance="low",
        difficulty="intermediate",
        key_success=["作品集展示", "平台信誉积累", "沟通能力", "按时交付"],
        common_challenges=["初期接单困难", "客户压价", "需求变更", "时间管理"],
        recommended_skills=["沟通谈判", "项目管理", "UI设计基础", "DevOps部署"]
    ),
    BusinessOption(
        id="tech_blog",
        name="技术博客变现",
        category="知识付费",
        description="在掘金、CSDN、知乎等平台写技术文章，通过广告、赞赏、付费专栏变现",
        core_skills=["技术写作", "某个技术领域专长", "PPT制作", "视频剪辑"],
        skill_weight={"技术写作": 0.9, "PPT制作": 0.5},
        time_requirement=5,
        time_flexibility="flexible",
        budget_min=0,
        budget_typical=500,
        income_conservative=500,
        income_moderate=3000,
        income_optimistic=10000,
        cashout_speed="gradual",
        city_relevance="low",
        difficulty="beginner",
        key_success=["持续输出", "垂直领域深耕", "SEO优化", "粉丝运营"],
        common_challenges=["变现周期长", "流量获取难", "内容同质化", "创作倦怠"],
        recommended_skills=["SEO优化", "数据分析", "内容营销", "社群运营"]
    ),
    BusinessOption(
        id="online_course",
        name="在线课程开发",
        category="知识付费",
        description="录制技术教程课程，上传到慕课网、网易云课堂、B站等平台",
        core_skills=["技术专长", "表达能力", "视频录制", "PPT制作"],
        skill_weight={"技术专长": 0.9, "表达能力": 0.7, "视频录制": 0.5},
        time_requirement=15,
        time_flexibility="flexible",
        budget_min=500,
        budget_typical=3000,
        income_conservative=1000,
        income_moderate=5000,
        income_optimistic=15000,
        cashout_speed="gradual",
        city_relevance="low",
        difficulty="intermediate",
        key_success=["垂直领域专业度", "课程营销", "平台合作", "口碑传播"],
        common_challenges=["录制周期长", "市场竞争激烈", "平台分成", "课程迭代"],
        recommended_skills=["课程设计", "视频后期", "营销推广", "用户运营"]
    ),
    BusinessOption(
        id="design_service",
        name="设计服务接单",
        category="技能变现",
        description="提供UI设计、logo设计、海报设计等服务，通过平台或个人渠道接单",
        core_skills=["UI设计", "PS", "AI", "Figma", " Sketch", "品牌设计"],
        skill_weight={"UI设计": 0.9, "PS": 0.8, "Figma": 0.7},
        time_requirement=8,
        time_flexibility="flexible",
        budget_min=0,
        budget_typical=1500,
        income_conservative=1500,
        income_moderate=5000,
        income_optimistic=12000,
        cashout_speed="immediate",
        city_relevance="medium",
        difficulty="intermediate",
        key_success=["作品集质量", "客户沟通", "快速出稿", "口碑积累"],
        common_challenges=["设计改稿", "客户压价", "版权问题", "时间截点"],
        recommended_skills=["动效设计", "3D设计", "营销设计", "品牌策略"]
    ),
    BusinessOption(
        id="ecommerce",
        name="电商运营",
        category="电商运营",
        description="在淘宝、拼多多、抖音等平台开店或做无货源电商",
        core_skills=["选品能力", "运营推广", "客服沟通", "数据分析"],
        skill_weight={"选品能力": 0.8, "运营推广": 0.7, "数据分析": 0.6},
        time_requirement=15,
        time_flexibility="fixed",
        budget_min=3000,
        budget_typical=10000,
        income_conservative=1000,
        income_moderate=5000,
        income_optimistic=20000,
        cashout_speed="gradual",
        city_relevance="high",
        difficulty="intermediate",
        key_success=["优质货源", "流量获取", "转化优化", "供应链管理"],
        common_challenges=["资金压力", "平台规则", "仓储物流", "退货率"],
        recommended_skills=["私域运营", "直播带货", "选品分析", "仓储管理"]
    ),
    BusinessOption(
        id="local_service",
        name="本地生活服务",
        category="本地服务",
        description="提供摄影、主持、家教、翻译、陪练等本地化服务",
        core_skills=["摄影", "主持", "外语", "教学", "特定运动"],
        skill_weight={"摄影": 0.9, "主持": 0.9, "外语": 0.8, "教学": 0.8},
        time_requirement=8,
        time_flexibility="fixed",
        budget_min=1000,
        budget_typical=5000,
        income_conservative=2000,
        income_moderate=6000,
        income_optimistic=15000,
        cashout_speed="immediate",
        city_relevance="high",
        difficulty="beginner",
        key_success=["服务质量", "口碑传播", "渠道拓展", "时间管理"],
        common_challenges=["时间受限", "服务质量波动", "客户拓展", "价格竞争"],
        recommended_skills=["营销推广", "客户管理", "服务标准化", "个人品牌"]
    ),
    BusinessOption(
        id="douyin_content",
        name="抖音内容创作",
        category="内容创作",
        description="在抖音创建垂直领域账号，通过广告、带货、直播变现",
        core_skills=["短视频制作", "内容策划", "表演/口才", "数据分析"],
        skill_weight={"短视频制作": 0.8, "内容策划": 0.7, "表演/口才": 0.6},
        time_requirement=12,
        time_flexibility="flexible",
        budget_min=1000,
        budget_typical=5000,
        income_conservative=500,
        income_moderate=3000,
        income_optimistic=50000,
        cashout_speed="gradual",
        city_relevance="medium",
        difficulty="intermediate",
        key_success=["内容差异化", "流量运营", "粉丝粘性", "变现路径清晰"],
        common_challenges=["流量红利消退", "内容创意枯竭", "变现周期长", "算法波动"],
        recommended_skills=["直播技巧", "电商带货", "私域导流", "数据分析"]
    ),
    BusinessOption(
        id="data_analysis",
        name="数据分析师兼职",
        category="技能变现",
        description="为企业提供数据分析服务，包括报表开发、数据清洗、BI可视化",
        core_skills=["SQL", "Python", "Excel", "BI工具", "业务理解"],
        skill_weight={"SQL": 0.9, "Python": 0.8, "Excel": 0.7, "BI工具": 0.7},
        time_requirement=10,
        time_flexibility="flexible",
        budget_min=0,
        budget_typical=1000,
        income_conservative=3000,
        income_moderate=8000,
        income_optimistic=15000,
        cashout_speed="immediate",
        city_relevance="medium",
        difficulty="intermediate",
        key_success=["业务理解", "数据可视化", "报告呈现", "沟通表达"],
        common_challenges=["需求理解偏差", "数据质量差", "交付周期紧", "定价困难"],
        recommended_skills=["机器学习", "数据挖掘", "数据治理", "行业知识"]
    ),
    BusinessOption(
        id="translation",
        name="翻译服务",
        category="本地服务",
        description="提供中英双语翻译服务，包括文档翻译、本地化、字幕翻译等",
        core_skills=["外语能力", "专业领域知识", "翻译工具", "中文功底"],
        skill_weight={"外语能力": 0.9, "专业领域知识": 0.7, "翻译工具": 0.5},
        time_requirement=6,
        time_flexibility="flexible",
        budget_min=0,
        budget_typical=500,
        income_conservative=1500,
        income_moderate=4000,
        income_optimistic=10000,
        cashout_speed="immediate",
        city_relevance="low",
        difficulty="intermediate",
        key_success=["翻译质量", "专业领域", "交付速度", "平台信誉"],
        common_challenges=["价格竞争", "机翻冲击", "专业术语", "时间压力"],
        recommended_skills=["CAT工具", "垂直领域深耕", "本地化知识", "多语言"]
    ),
    BusinessOption(
        id="miniprogram",
        name="小程序开发",
        category="技能变现",
        description="为企业或个人开发微信小程序，涵盖电商、工具、游戏等类型",
        core_skills=["JavaScript", "微信小程序框架", "后端开发", "产品思维"],
        skill_weight={"JavaScript": 0.9, "微信小程序框架": 0.9, "后端开发": 0.6},
        time_requirement=12,
        time_flexibility="flexible",
        budget_min=300,
        budget_typical=2000,
        income_conservative=3000,
        income_moderate=10000,
        income_optimistic=25000,
        cashout_speed="immediate",
        city_relevance="low",
        difficulty="intermediate",
        key_success=["产品设计", "用户体验", "推广渠道", "持续运营"],
        common_challenges=["获客困难", "审核规则", "技术更新快", "运营投入"],
        recommended_skills=["产品经理能力", "运营推广", "数据分析", "用户增长"]
    ),
]


def calculate_skill_match(profile_skills: List[str], business: BusinessOption) -> float:
    """计算技能匹配度"""
    if not profile_skills or not business.core_skills:
        return 0.3
    
    matched = 0
    total_weight = 0
    
    for skill in profile_skills:
        skill_lower = skill.lower()
        for core_skill, weight in business.skill_weight.items():
            if skill_lower in core_skill.lower() or core_skill.lower() in skill_lower:
                matched += weight
                total_weight += weight
                break
        else:
            # 检查是否在core_skills中
            for core_skill in business.core_skills:
                if skill_lower in core_skill.lower() or core_skill.lower() in skill_lower:
                    matched += 0.5
                    total_weight += 0.5
                    break
    
    return min(matched / max(total_weight, 1), 1.0) if total_weight > 0 else 0.3


def calculate_time_feasibility(weekly_hours: int, available_time: str, business: BusinessOption) -> float:
    """计算时间可行性"""
    if weekly_hours < business.time_requirement:
        return max(0.3, weekly_hours / business.time_requirement)
    
    time_bonus = 0.0
    if business.time_flexibility == "flexible":
        time_bonus = 0.15
    
    return min(0.7 + time_bonus + (weekly_hours - business.time_requirement) / 50, 1.0)


def calculate_budget_match(budget: int, business: BusinessOption) -> float:
    """计算资金匹配度"""
    if budget < business.budget_min:
        return max(0.2, budget / business.budget_min)
    
    if budget >= business.budget_typical:
        return min(0.9 + (budget - business.budget_typical) / business.budget_typical * 0.1, 1.0)
    
    return 0.7 + (budget - business.budget_min) / (business.budget_typical - business.budget_min) * 0.2


def calculate_city_relevance(city: str, business: BusinessOption) -> float:
    """计算城市适配度"""
    if not city:
        return 0.6
    
    city_lower = city.lower()
    
    if business.city_relevance == "low":
        return 0.85
    elif business.city_relevance == "medium":
        # 大城市更适合
        major_cities = ["北京", "上海", "广州", "深圳", "杭州", "成都", "武汉", "南京"]
        if any(c in city_lower for c in major_cities):
            return 0.85
        return 0.65
    else:  # high
        if any(c in city_lower for c in major_cities):
            return 0.95
        return 0.6


def calculate_overall_score(profile: Dict, business: BusinessOption) -> Tuple[float, Dict]:
    """计算综合匹配分数"""
    skill_score = calculate_skill_match(profile.get('skills', []), business)
    time_score = calculate_time_feasibility(profile.get('weekly_hours', 0), 
                                            profile.get('available_time', ''), 
                                            business)
    budget_score = calculate_budget_match(profile.get('budget', 0), business)
    city_score = calculate_city_relevance(profile.get('city', ''), business)
    
    # 变现偏好加权
    prefer_cashout = profile.get('prefer_cashout', 'both')
    cashout_bonus = 0.0
    if prefer_cashout == 'immediate' and business.cashout_speed == 'immediate':
        cashout_bonus = 0.05
    elif prefer_cashout == 'gradual' and business.cashout_speed == 'gradual':
        cashout_bonus = 0.03
    
    # 经验水平调整
    experience = profile.get('experience', 'none')
    experience_factor = {'none': 0.9, 'some': 1.0, 'experienced': 1.1}.get(experience, 1.0)
    
    # 综合分数
    weights = {'skill': 0.40, 'time': 0.25, 'budget': 0.20, 'city': 0.15}
    overall = (skill_score * weights['skill'] + 
               time_score * weights['time'] + 
               budget_score * weights['budget'] + 
               city_score * weights['city'] + cashout_bonus) * experience_factor
    
    breakdown = {
        'skill_match': round(skill_score * 100, 1),
        'time_feasibility': round(time_score * 100, 1),
        'budget_match': round(budget_score * 100, 1),
        'city_relevance': round(city_score * 100, 1),
        'overall': round(overall * 100, 1)
    }
    
    return overall, breakdown


def generate_recommendation(profile: Dict, business: BusinessOption, rank: int) -> Dict:
    """生成推荐方案详情"""
    score, breakdown = calculate_overall_score(profile, business)
    
    # 目标收入匹配度分析
    goal_monthly = profile.get('goal_monthly', 0) or profile.get('goal_yearly', 0) // 12
    goal_yearly = profile.get('goal_yearly', 0) or (goal_monthly * 12)
    
    income_analysis = {
        'conservative': business.income_conservative,
        'moderate': business.income_moderate,
        'optimistic': business.income_optimistic,
        'goal_compatible': 'high' if goal_monthly <= business.income_moderate else 'medium'
    }
    
    return {
        'rank': rank,
        'id': business.id,
        'name': business.name,
        'category': business.category,
        'description': business.description,
        'match_score': breakdown,
        'core_skills': business.core_skills,
        'recommended_skills': business.recommended_skills,
        'time_requirement': f"每周{business.time_requirement}小时+",
        'budget_requirement': f"启动资金{business.budget_min}-{business.budget_typical}元",
        'income_potential': income_analysis,
        'cashout_speed': business.cashout_speed,
        'difficulty': business.difficulty,
        'key_success_factors': business.key_success,
        'implementation_challenges': business.common_challenges,
        'skill_gap': list(set(business.core_skills) - set(profile.get('skills', [])))[:3],
        'improvement_suggestions': business.recommended_skills[:3]
    }


def format_recommendation_text(rec: Dict) -> str:
    """格式化输出推荐方案"""
    lines = []
    lines.append("\n" + "=" * 60)
    lines.append(f"【方案 {rec['rank']}】{rec['name']}")
    lines.append("=" * 60)
    lines.append(f"类别: {rec['category']} | 难度: {rec['difficulty']}")
    lines.append(f"匹配度评分: {rec['match_score']['overall']}%")
    lines.append(f"  - 技能匹配: {rec['match_score']['skill_match']}%")
    lines.append(f"  - 时间可行: {rec['match_score']['time_feasibility']}%")
    lines.append(f"  - 资金适配: {rec['match_score']['budget_match']}%")
    lines.append(f"  - 城市契合: {rec['match_score']['city_relevance']}%")
    lines.append("")
    lines.append(f"【简介】{rec['description']}")
    lines.append("")
    lines.append("【所需核心技能】")
    lines.append(f"  已有: {', '.join(rec['core_skills'][:3])}")
    lines.append(f"  需提升: {', '.join(rec['skill_gap'])}")
    lines.append("")
    lines.append("【投入要求】")
    lines.append(f"  时间: {rec['time_requirement']}")
    lines.append(f"  资金: {rec['budget_requirement']}")
    lines.append("")
    lines.append("【预期收入】")
    lines.append(f"  保守: {rec['income_potential']['conservative']}元/月")
    lines.append(f"  中等: {rec['income_potential']['moderate']}元/月")
    lines.append(f"  乐观: {rec['income_potential']['optimistic']}元/月")
    lines.append("")
    lines.append("【实施难点】")
    for i, challenge in enumerate(rec['implementation_challenges'], 1):
        lines.append(f"  {i}. {challenge}")
    lines.append("")
    lines.append("【关键成功要点】")
    for i, factor in enumerate(rec['key_success_factors'], 1):
        lines.append(f"  {i}. {factor}")
    lines.append("")
    lines.append("【技能提升建议】")
    lines.append(f"  {', '.join(rec['improvement_suggestions'])}")
    lines.append("=" * 60)
    
    return "\n".join(lines)


def parse_args():
    parser = argparse.ArgumentParser(description='智能副业匹配算法')
    parser.add_argument('--profile', type=str, required=True, help='用户画像JSON文件路径')
    parser.add_argument('--top', type=int, default=3, help='返回前N个推荐')
    parser.add_argument('--output', type=str, help='输出文件路径')
    return parser.parse_args()


def main():
    args = parse_args()
    
    # 读取用户画像
    if not os.path.exists(args.profile):
        # 尝试作为JSON字符串
        try:
            profile = json.loads(args.profile)
        except:
            print(f"错误: 找不到文件 {args.profile}")
            sys.exit(1)
    else:
        with open(args.profile, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # 处理嵌套结构: {"profile": {...}} 或直接 {...}
            if isinstance(data, dict) and 'profile' in data:
                profile = data.get('profile', {})
            elif isinstance(data, dict):
                profile = data
            else:
                profile = {}
    
    # 计算所有方案的匹配度
    scores = []
    for business in BUSINESS_DATABASE:
        score, breakdown = calculate_overall_score(profile, business)
        scores.append((business, score, breakdown))
    
    # 排序并取前N个
    scores.sort(key=lambda x: x[1], reverse=True)
    top_recommendations = scores[:args.top]
    
    # 生成推荐结果
    recommendations = []
    print("\n" + "#" * 60)
    print("副业匹配推荐结果")
    print(f"用户: {profile.get('name', '匿名')} | 职业: {profile.get('profession', '-')}")
    print(f"每周时间: {profile.get('weekly_hours', 0)}小时 | 预算: {profile.get('budget', 0)}元")
    print("#" * 60)
    
    for rank, (business, score, breakdown) in enumerate(top_recommendations, 1):
        rec = generate_recommendation(profile, business, rank)
        recommendations.append(rec)
        print(format_recommendation_text(rec))
    
    # 输出选择提示
    print("\n" + "-" * 60)
    print("请告诉我你倾向于哪个方案（1/2/3），我将为你生成详细执行计划")
    print("-" * 60)
    
    # 保存结果
    result = {
        'profile': profile,
        'recommendations': recommendations,
        'generated_at': None  # 可添加时间戳
    }
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"\n结果已保存至: {args.output}")
    
    # 输出JSON供后续使用
    print("\n[JSON_OUTPUT]")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
