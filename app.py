import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# 页面基础设置
# =====================================================
st.set_page_config(
    page_title="散货船资产配置智能辅助决策系统",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 全局样式
# =====================================================
st.markdown(
    """
    <style>
    .stApp {
        background-color: #f4f7fb;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .block-container {
        padding-top: 1rem;
        padding-left: 1.4rem;
        padding-right: 1.4rem;
        padding-bottom: 1rem;
    }

    .top-header {
        background: linear-gradient(90deg, #0052a5 0%, #006bd6 100%);
        color: white;
        padding: 18px 24px;
        border-radius: 12px;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(0, 82, 165, 0.25);
    }

    .top-title {
        font-size: 28px;
        font-weight: 800;
        margin-bottom: 4px;
    }

    .top-subtitle {
        font-size: 14px;
        color: #d9ecff;
    }

    .metric-card {
        background-color: white;
        padding: 16px 18px;
        border-radius: 12px;
        border-left: 5px solid #006bd6;
        box-shadow: 0 3px 12px rgba(20, 50, 90, 0.08);
        height: 105px;
        margin-bottom: 14px;
    }

    .metric-label {
        color: #5c6b82;
        font-size: 14px;
        margin-bottom: 8px;
        font-weight: 600;
    }

    .metric-value {
        color: #003b78;
        font-size: 28px;
        font-weight: 800;
        line-height: 1.1;
    }

    .metric-note {
        color: #7d8da3;
        font-size: 12px;
        margin-top: 7px;
    }

    .section-title {
        background: #eef4fb;
        padding: 10px 14px;
        border-radius: 10px;
        font-size: 18px;
        font-weight: 750;
        color: #003b78;
        margin-top: 6px;
        margin-bottom: 10px;
        border-left: 4px solid #006bd6;
    }

    .tag-blue {
        display: inline-block;
        background-color: #e7f1ff;
        color: #0052a5;
        padding: 5px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin-right: 6px;
        margin-bottom: 8px;
    }

    .tag-orange {
        display: inline-block;
        background-color: #fff4e6;
        color: #d46b08;
        padding: 5px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin-right: 6px;
        margin-bottom: 8px;
    }

    .tag-green {
        display: inline-block;
        background-color: #e9f8ef;
        color: #1b7f3a;
        padding: 5px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin-right: 6px;
        margin-bottom: 8px;
    }

    .risk-box {
        background-color: #fff7e6;
        border-left: 5px solid #fa8c16;
        padding: 13px;
        border-radius: 10px;
        margin-bottom: 10px;
        font-size: 14px;
        color: #5f3b00;
    }

    .success-box {
        background-color: #edf9f0;
        border-left: 5px solid #2f9e44;
        padding: 13px;
        border-radius: 10px;
        margin-bottom: 10px;
        font-size: 14px;
        color: #1b5e20;
    }

    .danger-box {
        background-color: #fff1f0;
        border-left: 5px solid #cf1322;
        padding: 13px;
        border-radius: 10px;
        margin-bottom: 10px;
        font-size: 14px;
        color: #7f1d1d;
    }

    section[data-testid="stSidebar"] {
        background-color: #0b376d;
    }

    section[data-testid="stSidebar"] * {
        color: white;
    }

    .sidebar-title {
        font-size: 20px;
        font-weight: 800;
        color: white;
        margin-bottom: 16px;
    }

    div[data-testid="stDataFrame"] {
        background-color: white;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =====================================================
# 模拟数据
# =====================================================
fleet_data = pd.DataFrame({
    "吨级": ["23000吨级", "35000吨级", "50000吨级", "65000吨级"],
    "数量": [5, 4, 6, 3],
    "平均船龄": [13.8, 9.2, 6.8, 10.5],
    "年运力贡献/万吨": [92, 126, 258, 210],
    "维护费/亿元": [1.15, 1.06, 1.85, 1.68]
})

age_data = pd.DataFrame({
    "船龄区间": ["0-5年", "6-10年", "11-15年", "15年以上"],
    "数量": [4, 6, 5, 3]
})

price_data = pd.DataFrame({
    "年份": list(range(2020, 2031)),
    "新造船价格指数": [820, 845, 870, 930, 980, 1008, 1035, 1068, 1095, 1112, 1128],
    "二手船价格指数": [760, 775, 805, 860, 925, 965, 990, 1005, 1022, 1038, 1045],
    "拆船价格指数": [620, 650, 670, 695, 720, 735, 742, 750, 758, 765, 770]
})

charter_price_data = pd.DataFrame({
    "年份": list(range(2020, 2031)),
    "23000吨级长租日租金": [8500, 9200, 9800, 11000, 12500, 13200, 13800, 14200, 14600, 15000, 15300],
    "35000吨级长租日租金": [10500, 11200, 12000, 13500, 15200, 16000, 16800, 17300, 17800, 18200, 18500],
    "50000吨级长租日租金": [13500, 14500, 15600, 17500, 19800, 21000, 22000, 22800, 23500, 24000, 24500],
    "65000吨级长租日租金": [16500, 17800, 19000, 21200, 24000, 25500, 26800, 27600, 28400, 29000, 29600]
})

suggested_plan_data = pd.DataFrame({
    "配置类型": ["建议卖出", "建议新造", "建议购买", "建议长租"],
    "配置内容": [
        "卖出1艘23000吨级老旧船",
        "新造2艘50000吨级船",
        "购买1艘35000吨级二手船",
        "长租1艘65000吨级船"
    ],
    "主要目的": [
        "降低老旧船维护成本与停航风险",
        "补充中长期稳定自有运力",
        "以较短周期补充适配运力",
        "增强运力弹性，降低一次性投资压力"
    ],
    "预期影响": [
        "维护费下降，资产结构年轻化",
        "提升主力船型运力保障能力",
        "改善船队吨级结构",
        "提升高峰需求应对能力"
    ]
})

strategy_indicator_data = pd.DataFrame({
    "指标": ["维护费下降", "年利润提升", "运力保障率", "预计回本周期"],
    "结果": [18, 40, 97.4, 14.0],
    "单位": ["%", "%", "%", "年"]
})

ship_list = pd.DataFrame({
    "船舶编号": ["V001", "V002", "V003", "V004", "V005", "V006"],
    "吨级": ["23000吨级", "23000吨级", "35000吨级", "50000吨级", "65000吨级", "50000吨级"],
    "船龄": [18, 16, 9, 6, 11, 4],
    "状态评估": ["建议退出", "重点观察", "核心保有", "核心保有", "重点观察", "核心保有"],
    "预计残值/万元": [3200, 3600, 6800, 9800, 11200, 10500]
})

risk_data = pd.DataFrame({
    "风险类别": ["船龄风险", "价格风险", "需求风险", "维护风险", "外部运力风险"],
    "风险等级": ["高", "中", "中", "高", "中"],
    "说明": [
        "部分船舶超过15年，存在维修成本上升风险",
        "新造船价格处于中高位",
        "铁矿石运输需求存在波动",
        "老旧船舶停航维修概率增加",
        "租船市场价格可能上行"
    ]
})

# =====================================================
# 相关参数一览：外部参数与内部参数
# =====================================================
external_params = pd.DataFrame({
    "数据类别": [
        "船舶资产市场数据", "船舶资产市场数据", "船舶资产市场数据", "船舶资产市场数据", "船舶资产市场数据",
        "航运市场景气数据", "航运市场景气数据", "航运市场景气数据", "航运市场景气数据",
        "大宗商品与贸易需求数据", "大宗商品与贸易需求数据", "大宗商品与贸易需求数据", "大宗商品与贸易需求数据",
        "成本与金融数据", "成本与金融数据", "成本与金融数据",
        "政策与监管数据", "政策与监管数据", "政策与监管数据", "政策与监管数据",
        "地缘政治与突发事件数据", "地缘政治与突发事件数据", "地缘政治与突发事件数据"
    ],
    "具体数据内容": [
        "新造船市场", "二手船市场", "船舶退出处置市场", "市场船队结构", "船厂订单与产能",
        "干散货市场指数", "铁矿石相关航线运价", "期租与租船市场", "市场运力利用情况",
        "铁矿石贸易数据", "钢铁产业数据", "港口吞吐数据", "全球干散货贸易",
        "燃油价格", "钢材与船板价格", "汇率与利率",
        "环保政策", "船舶能效规则", "港口政策", "贸易与产业政策",
        "地缘政治风险", "航运通道风险", "极端事件"
    ],
    "虚拟值": [
        "新造船价格指数 1008.6", "二手船价格指数 965.0", "拆船价格指数 735.0", "市场运力增长 2.8%", "订单/运力比 8.6%",
        "BDI 3031 点", "铁矿石主航线运价偏强", "期租日租金 22000 美元/天", "船队利用率 86%",
        "进口矿价格 112 美元/干吨", "粗钢产量小幅回升", "矿石港吞吐量同比 +3.5%", "干散货贸易量同比 +2.2%",
        "VLSFO 836 美元/吨", "船板价格指数 104.5", "美元兑人民币 7.20",
        "绿色航运政策趋严", "EEXI/CII 约束增强", "重点港口环保要求提升", "铁矿石进口政策稳定",
        "局部航线冲突风险上升", "主要通道绕航风险中等", "极端天气频次上升"
    ],
    "属性": [
        "风险", "中性", "利好", "利好", "风险",
        "利好", "利好", "风险", "利好",
        "利好", "利好", "利好", "利好",
        "风险", "风险", "风险",
        "风险", "风险", "风险", "利好",
        "风险", "风险", "风险"
    ],
    "含义说明": [
        "新造船价格偏高，购置成本压力较大",
        "二手船价格仍处于较高区间，需谨慎选择船龄与吨级",
        "拆船价格较高，有利于老旧船退出处置",
        "市场运力温和增长，有利于租船选择",
        "船厂订单相对充足，可能推高新造船交付成本",
        "干散货市场景气度较强，有利于船舶资产收益",
        "铁矿石航线运价偏强，有利于运输收益",
        "期租价格偏高，外部运力成本存在压力",
        "利用率较高，说明市场需求较强",
        "铁矿石价格处于较活跃区间，运输需求支撑较强",
        "钢铁生产回升，有利于铁矿石运输需求",
        "港口吞吐增长，有利于运输组织稳定",
        "全球干散货贸易增长，对散货船需求形成支撑",
        "燃油价格较高，将推高船舶运营成本",
        "船板价格较高，推高新造船成本",
        "汇率和利率波动会影响购船和融资成本",
        "环保政策趋严，老旧船继续运营压力增加",
        "能效规则趋严，低能效船舶面临淘汰风险",
        "港口环保要求提升，增加船舶适配压力",
        "贸易政策稳定，有利于需求预期",
        "地缘政治风险可能影响航线稳定性",
        "航运通道风险会增加运输周期和成本",
        "极端天气可能导致港口等待和航次延误"
    ]
})

internal_params = pd.DataFrame({
    "数据类别": [
        "船队基础资产数据", "船队基础资产数据", "船队基础资产数据", "船队基础资产数据",
        "船舶运营数据", "船舶运营数据", "船舶运营数据", "船舶运营数据", "船舶运营数据",
        "运输需求数据", "运输需求数据", "运输需求数据", "运输需求数据",
        "租船与外部运力数据", "租船与外部运力数据", "租船与外部运力数据", "租船与外部运力数据",
        "财务预算数据", "财务预算数据", "财务预算数据", "财务预算数据"
    ],
    "数据内容": [
        "船舶基本信息", "船舶技术状态", "船舶资产价值", "船舶适配性",
        "航次数据", "货运数据", "时间数据", "收入数据", "运营成本",
        "年度运输计划", "航线需求", "货源稳定性", "运力保障要求",
        "历史租船合同", "外部运力价格", "外部船源", "履约表现",
        "投资预算", "资金成本", "折旧与资产管理", "经营目标"
    ],
    "虚拟值": [
        "18 艘，自有船队", "3 艘需重点观察", "资产估值约 42 亿元", "主力船型匹配度 82%",
        "年均航次 286 次", "年运量 824 万吨", "平均在港时间 42 小时", "年度运输收入 18.6 亿元", "年度运营成本 11.4 亿元",
        "年度需求 824 万吨", "核心航线 6 条", "长协货源占比 72%", "最低自有运力比例 60%",
        "历史长租船 4 艘", "外部租价偏高", "可用外部船源 12 艘", "履约准时率 91%",
        "年度预算 8 亿元", "综合资金成本 4.2%", "老旧船折旧压力较高", "年利润提升目标 40%"
    ],
    "属性": [
        "中性", "风险", "利好", "利好",
        "利好", "利好", "风险", "利好", "风险",
        "利好", "利好", "利好", "中性",
        "中性", "风险", "利好", "利好",
        "中性", "风险", "风险", "利好"
    ],
    "含义说明": [
        "形成船队基础资产档案",
        "部分船舶技术状态偏弱，需要重点跟踪",
        "资产规模较大，有利于形成稳定运力基础",
        "主力船型与铁矿石运输任务匹配度较高",
        "航次规模稳定，说明船队运营基础较好",
        "货运规模对自有运力形成稳定支撑",
        "在港时间偏长，可能影响船舶周转效率",
        "收入规模较稳定",
        "运营成本较高，需要通过结构优化降低成本",
        "年度运输需求明确，有利于制定配置方案",
        "核心航线稳定，有利于船型组合设计",
        "长协货源比例较高，有利于自有运力配置",
        "作为资产配置优化中的约束条件",
        "已有外部运力使用基础",
        "租价偏高会提高外部运力使用成本",
        "外部船源可补充阶段性运力缺口",
        "履约表现较好，外部运力风险可控",
        "预算规模作为购船和租船方案约束",
        "资金成本上升会延长投资回收期",
        "老旧船折旧和残值管理压力较大",
        "经营目标明确，有利于评价配置方案"
    ]
})

# =====================================================
# 公共组件
# =====================================================
def top_header():
    st.markdown(
        """
        <div class="top-header">
            <div class="top-title">散货船资产配置智能辅助决策系统</div>
            <div class="top-subtitle">Bulk Carrier Asset Allocation Intelligent Decision Support System</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def metric_card(label, value, note):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_title(title):
    st.markdown(f"""<div class="section-title">{title}</div>""", unsafe_allow_html=True)


def risk_box(text):
    st.markdown(f'<div class="risk-box">{text}</div>', unsafe_allow_html=True)


def success_box(text):
    st.markdown(f'<div class="success-box">{text}</div>', unsafe_allow_html=True)


def danger_box(text):
    st.markdown(f'<div class="danger-box">{text}</div>', unsafe_allow_html=True)


def style_param_table(df):
    def color_status(value):
        if value == "利好":
            return "background-color: #e9f8ef; color: #1b7f3a; font-weight: 700;"
        elif value == "风险":
            return "background-color: #fff1f0; color: #cf1322; font-weight: 700;"
        elif value == "中性":
            return "background-color: #eef4fb; color: #0052a5; font-weight: 700;"
        return ""

    try:
        return df.style.map(color_status, subset=["属性"])
    except AttributeError:
        return df.style.applymap(color_status, subset=["属性"])


# =====================================================
# 决策报告字段生成与逻辑链生成
# =====================================================
def get_param_value(df, name_col, name, value_col="虚拟值"):
    rows = df[df[name_col] == name]
    if len(rows) == 0:
        return "-"
    return rows.iloc[0][value_col]


def get_param_attr(df, name_col, name):
    rows = df[df[name_col] == name]
    if len(rows) == 0:
        return "中性"
    return rows.iloc[0]["属性"]


def build_report_fields():
    external_good_count = external_params["属性"].eq("利好").sum()
    external_risk_count = external_params["属性"].eq("风险").sum()
    internal_good_count = internal_params["属性"].eq("利好").sum()
    internal_risk_count = internal_params["属性"].eq("风险").sum()

    total_good_count = external_good_count + internal_good_count
    total_risk_count = external_risk_count + internal_risk_count

    old_ship_count = int(age_data.loc[age_data["船龄区间"] == "15年以上", "数量"].iloc[0])
    main_ship_type = fleet_data.loc[fleet_data["数量"].idxmax(), "吨级"]
    main_ship_count = int(fleet_data["数量"].max())

    fields = {
        "report_name": "散货船资产配置智能辅助决策报告",
        "strategy_name": "建议配置策略",
        "planning_year": year,
        "budget": budget,
        "ship_type_filter": ship_type,

        "sell_action": "卖出1艘23000吨级老旧船",
        "newbuild_action": "新造2艘50000吨级船",
        "secondhand_action": "购买1艘35000吨级二手船",
        "charter_action": "长租1艘65000吨级船",

        "total_ships": 18,
        "average_age": "9.6年",
        "old_ship_count": old_ship_count,
        "main_ship_type": main_ship_type,
        "main_ship_count": main_ship_count,

        "annual_demand": get_param_value(internal_params, "数据内容", "年度运输计划"),
        "route_demand": get_param_value(internal_params, "数据内容", "航线需求"),
        "cargo_stability": get_param_value(internal_params, "数据内容", "货源稳定性"),
        "own_capacity_requirement": get_param_value(internal_params, "数据内容", "运力保障要求"),
        "annual_budget": get_param_value(internal_params, "数据内容", "投资预算"),
        "capital_cost": get_param_value(internal_params, "数据内容", "资金成本"),
        "operation_cost": get_param_value(internal_params, "数据内容", "运营成本"),
        "fleet_technical_status": get_param_value(internal_params, "数据内容", "船舶技术状态"),
        "fleet_matching": get_param_value(internal_params, "数据内容", "船舶适配性"),
        "external_ship_source": get_param_value(internal_params, "数据内容", "外部船源"),
        "external_performance": get_param_value(internal_params, "数据内容", "履约表现"),

        "newbuild_market": get_param_value(external_params, "具体数据内容", "新造船市场"),
        "secondhand_market": get_param_value(external_params, "具体数据内容", "二手船市场"),
        "scrap_market": get_param_value(external_params, "具体数据内容", "船舶退出处置市场"),
        "fleet_supply": get_param_value(external_params, "具体数据内容", "市场船队结构"),
        "shipyard_order": get_param_value(external_params, "具体数据内容", "船厂订单与产能"),
        "bdi": get_param_value(external_params, "具体数据内容", "干散货市场指数"),
        "iron_ore_freight": get_param_value(external_params, "具体数据内容", "铁矿石相关航线运价"),
        "charter_market": get_param_value(external_params, "具体数据内容", "期租与租船市场"),
        "fleet_utilization": get_param_value(external_params, "具体数据内容", "市场运力利用情况"),
        "iron_ore_trade": get_param_value(external_params, "具体数据内容", "铁矿石贸易数据"),
        "steel_industry": get_param_value(external_params, "具体数据内容", "钢铁产业数据"),
        "port_throughput": get_param_value(external_params, "具体数据内容", "港口吞吐数据"),
        "bulk_trade": get_param_value(external_params, "具体数据内容", "全球干散货贸易"),
        "fuel_price": get_param_value(external_params, "具体数据内容", "燃油价格"),
        "steel_plate_price": get_param_value(external_params, "具体数据内容", "钢材与船板价格"),
        "exchange_rate": get_param_value(external_params, "具体数据内容", "汇率与利率"),
        "environment_policy": get_param_value(external_params, "具体数据内容", "环保政策"),
        "energy_rule": get_param_value(external_params, "具体数据内容", "船舶能效规则"),
        "port_policy": get_param_value(external_params, "具体数据内容", "港口政策"),
        "geo_risk": get_param_value(external_params, "具体数据内容", "地缘政治风险"),
        "channel_risk": get_param_value(external_params, "具体数据内容", "航运通道风险"),
        "extreme_event": get_param_value(external_params, "具体数据内容", "极端事件"),

        "external_param_count": len(external_params),
        "internal_param_count": len(internal_params),
        "external_good_count": int(external_good_count),
        "external_risk_count": int(external_risk_count),
        "internal_good_count": int(internal_good_count),
        "internal_risk_count": int(internal_risk_count),
        "total_good_count": int(total_good_count),
        "total_risk_count": int(total_risk_count),

        "maintenance_reduction": "18%",
        "profit_increase": "40%",
        "capacity_guarantee": "97.4%",
        "payback_period": "14年",
    }

    return fields


def build_logic_chains(fields):
    chains = []

    if fields["old_ship_count"] >= 3:
        chains.append({
            "title": "船龄风险与政策约束推动老旧船退出",
            "params": [
                f"15年以上船舶数量为 {fields['old_ship_count']} 艘",
                f"船舶技术状态：{fields['fleet_technical_status']}",
                f"环保政策：{fields['environment_policy']}",
                f"能效规则：{fields['energy_rule']}",
                f"拆船市场：{fields['scrap_market']}"
            ],
            "judgement": "老旧船舶在维修成本、停航风险、能效合规和残值管理方面压力较高，继续持有会削弱船队运营稳定性。",
            "action": fields["sell_action"],
            "effect": "降低维修成本和停航风险，改善船队年龄结构，并释放低效资产占用。"
        })

    if "824" in fields["annual_demand"] or "72" in fields["cargo_stability"]:
        chains.append({
            "title": "运输需求稳定支撑主力自有运力补充",
            "params": [
                f"年度运输计划：{fields['annual_demand']}",
                f"航线需求：{fields['route_demand']}",
                f"货源稳定性：{fields['cargo_stability']}",
                f"铁矿石贸易数据：{fields['iron_ore_trade']}",
                f"港口吞吐数据：{fields['port_throughput']}"
            ],
            "judgement": "企业铁矿石运输需求和核心航线较为稳定，长期依赖外部租船会受到租金波动和船源可得性影响。",
            "action": fields["newbuild_action"],
            "effect": "提升自有主力运力保障能力，增强长期运输任务的可控性。"
        })

    chains.append({
        "title": "新造船交付周期较长，二手船用于快速补充适配运力",
        "params": [
            f"二手船市场：{fields['secondhand_market']}",
            f"市场船队结构：{fields['fleet_supply']}",
            f"船舶适配性：{fields['fleet_matching']}",
            f"年度运输计划：{fields['annual_demand']}"
        ],
        "judgement": "新造船难以立即形成有效运力，若只依靠新造船补充，短期可能无法覆盖阶段性运力缺口。",
        "action": fields["secondhand_action"],
        "effect": "缩短运力补充周期，提高船队结构灵活性。"
    })

    if fields["total_risk_count"] >= 10:
        chains.append({
            "title": "外部风险较多，需要通过长租船保持运力弹性",
            "params": [
                f"期租与租船市场：{fields['charter_market']}",
                f"外部船源：{fields['external_ship_source']}",
                f"履约表现：{fields['external_performance']}",
                f"地缘政治风险：{fields['geo_risk']}",
                f"航运通道风险：{fields['channel_risk']}",
                f"极端事件：{fields['extreme_event']}"
            ],
            "judgement": "外部市场存在不确定性，完全依赖自有船扩张会增加固定资产压力，而完全依赖现货租船又会暴露在租价波动中。",
            "action": fields["charter_action"],
            "effect": "在不显著增加固定资产规模的前提下提高运力保障能力和应急弹性。"
        })

    if get_param_attr(external_params, "具体数据内容", "燃油价格") == "风险" or get_param_attr(internal_params, "数据内容", "资金成本") == "风险":
        chains.append({
            "title": "成本与资金约束要求控制投资节奏",
            "params": [
                f"燃油价格：{fields['fuel_price']}",
                f"钢材与船板价格：{fields['steel_plate_price']}",
                f"汇率与利率：{fields['exchange_rate']}",
                f"年度投资预算：{fields['annual_budget']}",
                f"资金成本：{fields['capital_cost']}"
            ],
            "judgement": "燃油、船板、汇率和资金成本均会影响购船成本、运营成本和投资回收期，因此不宜采用一次性大规模扩张策略。",
            "action": "采用分阶段购置与租赁组合策略",
            "effect": "控制资本开支压力，降低市场价格波动对配置方案的冲击。"
        })

    return chains


def render_logic_chains(chains):
    text = ""

    for i, chain in enumerate(chains, start=1):
        params_text = "\n".join([f"- {p}" for p in chain["params"]])

        text += f"""
### 逻辑链 {i}：{chain["title"]}

**相关参数：**

{params_text}

**判断逻辑：**  
{chain["judgement"]}

**决策动作：**  
{chain["action"]}

**预期效果：**  
{chain["effect"]}

---
"""
    return text


def build_report_markdown(fields, chains):
    logic_chain_text = render_logic_chains(chains)

    report = f"""
# {fields["report_name"]}

## 一、建议配置策略

本系统建议执行 **“{fields["strategy_name"]}”**。具体包括：

- **建议卖出**：{fields["sell_action"]}；
- **建议新造**：{fields["newbuild_action"]}；
- **建议购买**：{fields["secondhand_action"]}；
- **建议长租**：{fields["charter_action"]}。

该策略不是单一扩张方案，而是基于外部市场参数、企业内部经营参数、船队结构和运输需求约束形成的组合配置建议。其核心思路是：**退出低效老旧运力，补充主力吨级自有运力，利用二手船快速补缺，并通过长租船保持外部弹性。**

---

## 二、报告生成字段概览

| 字段类别 | 本次取值 |
|---|---|
| 规划年份 | {fields["planning_year"]} |
| 年度投资预算 | {fields["budget"]} 亿元 |
| 现有船舶数量 | {fields["total_ships"]} 艘 |
| 平均船龄 | {fields["average_age"]} |
| 15年以上船舶 | {fields["old_ship_count"]} 艘 |
| 主力吨级 | {fields["main_ship_type"]} |
| 年度运输需求 | {fields["annual_demand"]} |
| 长协货源情况 | {fields["cargo_stability"]} |
| 外部利好参数 | {fields["external_good_count"]} 项 |
| 外部风险参数 | {fields["external_risk_count"]} 项 |
| 内部利好参数 | {fields["internal_good_count"]} 项 |
| 内部风险参数 | {fields["internal_risk_count"]} 项 |

---

## 三、基于相关参数的综合判断

### 1. 外部市场判断

系统共识别外部参数 **{fields["external_param_count"]} 项**，其中利好参数 **{fields["external_good_count"]} 项**，风险参数 **{fields["external_risk_count"]} 项**。

当前外部市场的主要支撑因素包括：**{fields["bdi"]}、{fields["iron_ore_freight"]}、{fields["port_throughput"]}、{fields["bulk_trade"]}**。这些因素说明干散货市场和铁矿石运输需求仍具有一定支撑，企业补充运力具有业务合理性。

与此同时，外部市场也存在约束因素，包括：**{fields["newbuild_market"]}、{fields["shipyard_order"]}、{fields["fuel_price"]}、{fields["steel_plate_price"]}、{fields["exchange_rate"]}**。这些因素说明一次性大规模新造船可能带来较高投资成本和运营成本压力。

因此，外部环境支持企业进行结构性运力补充，但不支持简单激进扩张。

### 2. 内部经营判断

系统共识别内部参数 **{fields["internal_param_count"]} 项**，其中利好参数 **{fields["internal_good_count"]} 项**，风险参数 **{fields["internal_risk_count"]} 项**。

内部经营方面，**{fields["annual_demand"]}、{fields["route_demand"]}、{fields["cargo_stability"]}** 表明企业运输需求具有稳定基础，适合配置一定比例的自有运力。

但同时，**{fields["fleet_technical_status"]}、{fields["operation_cost"]}、{fields["capital_cost"]}** 表明船队存在老旧船管理、运营成本和资金成本压力。因此，配置方案需要兼顾运力保障和成本控制。

---

## 四、参数到决策的逻辑链

{logic_chain_text}

## 五、预期效果

按照当前模拟测算，建议配置策略预计可实现以下效果：

| 指标 | 结果 | 解释 |
|---|---:|---|
| 维护费下降 | {fields["maintenance_reduction"]} | 主要来自老旧船退出和船队结构优化 |
| 年利润提升 | {fields["profit_increase"]} | 来自主力运力提升、成本下降和运输保障能力增强 |
| 运力保障率 | {fields["capacity_guarantee"]} | 新造、二手购买和长租共同补充有效运力 |
| 预计投资回收周期 | {fields["payback_period"]} | 在预算约束下处于可接受区间 |

---

## 六、风险提示

尽管建议配置策略具有较好的综合效果，但仍需关注以下风险：

1. **新造船价格风险**：{fields["newbuild_market"]}，若一次性下单规模过大，可能增加购置成本和回收周期；
2. **燃油与运营成本风险**：{fields["fuel_price"]}，可能削弱利润改善效果；
3. **融资成本风险**：{fields["capital_cost"]}，可能拉长投资回收周期；
4. **租船市场风险**：{fields["charter_market"]}，长租船比例不宜过高；
5. **外部冲击风险**：{fields["geo_risk"]}、{fields["channel_risk"]}、{fields["extreme_event"]}，可能影响运输稳定性。

因此，建议在执行过程中采用 **分阶段实施、滚动评估、动态调整** 的方式推进。

---

## 七、结论

综合外部市场参数、内部经营参数、船队结构、运输需求和风险因素，系统建议执行 **“{fields["strategy_name"]}”**。

该策略的决策逻辑可以概括为：

> **需求稳定，支持补充自有主力运力；  
> 老旧船风险上升，推动低效资产退出；  
> 新造船成本偏高，要求控制投资节奏；  
> 市场存在不确定性，需要保留租船弹性。**

因此，建议采用 **“老旧船退出 + 主力船型新造 + 二手船补缺 + 长租船增强弹性”** 的组合配置方式，实现船队结构优化、运力保障提升、运营成本下降和风险可控。
"""
    return report


# =====================================================
# 侧边栏
# =====================================================
st.sidebar.markdown('<div class="sidebar-title">⚓ 功能导航</div>', unsafe_allow_html=True)

page = st.sidebar.radio(
    "请选择模块",
    ["首页", "船队结构分析", "价格预测", "建议配置策略", "相关参数一览", "风险预警", "决策报告"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 参数筛选")

year = st.sidebar.selectbox("规划年份", [2026, 2027, 2028, 2029, 2030])
ship_type = st.sidebar.selectbox("船舶类型", ["全部", "23000吨级", "35000吨级", "50000吨级", "65000吨级"])
budget = st.sidebar.slider("年度投资预算（亿元）", 1.0, 20.0, 8.0, 0.5)

st.sidebar.markdown("---")
st.sidebar.write("当前版本：V0.7 原型版")
st.sidebar.write("数据状态：模拟数据")
st.sidebar.write("报告状态：动态模板生成")

top_header()

# =====================================================
# 首页
# =====================================================
if page == "首页":
    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        metric_card("现有船舶数量", "18 艘", "自有散货船队规模")
    with c2:
        metric_card("平均船龄", "9.6 年", "较上年下降 0.8 年")
    with c3:
        metric_card("年度运力需求", "824 万吨", "铁矿石运输需求")
    with c4:
        metric_card("建议新增运力", "97.4 万吨", "建议配置策略")
    with c5:
        metric_card("预计回本周期", "14.0 年", "综合投资回收期")

    left, middle, right = st.columns([1.15, 1.7, 1.05])

    with left:
        section_title("船队结构")
        fig_pie = px.pie(fleet_data, values="数量", names="吨级", hole=0.48)
        fig_pie.update_layout(
            height=310,
            margin=dict(l=5, r=5, t=20, b=5),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_pie, use_container_width=True)

        section_title("船龄结构")
        fig_age = px.bar(age_data, x="船龄区间", y="数量", text="数量")
        fig_age.update_layout(
            height=260,
            margin=dict(l=5, r=5, t=20, b=5),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig_age, use_container_width=True)

    with middle:
        section_title("新造船 / 二手船 / 拆船价格趋势")
        fig_line = px.line(
            price_data,
            x="年份",
            y=["新造船价格指数", "二手船价格指数", "拆船价格指数"],
            markers=True
        )
        fig_line.update_layout(
            height=385,
            margin=dict(l=5, r=5, t=20, b=5),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend_title_text=""
        )
        st.plotly_chart(fig_line, use_container_width=True)

        section_title("建议配置策略")
        st.markdown(
            """
            <span class="tag-blue">建议卖出：1艘23000吨级老旧船</span>
            <span class="tag-green">建议新造：2艘50000吨级船</span>
            <span class="tag-blue">建议购买：1艘35000吨级二手船</span>
            <span class="tag-orange">建议长租：1艘65000吨级船</span>
            """,
            unsafe_allow_html=True
        )
        st.dataframe(suggested_plan_data, use_container_width=True, hide_index=True)

    with right:
        section_title("风险预警")
        risk_box("⚠️ 新造船价格处于中高位，建议分阶段推进新造计划。")
        danger_box("❗ 15年以上船舶共 3 艘，维护成本和停航风险偏高。")
        success_box("✅ 建议配置策略可使维护费预计下降 18%。")

        section_title("策略效果")
        st.metric("运力保障率", "97.4%", "+4.6%")
        st.metric("维护费下降", "18%", "+6%")
        st.metric("年利润提升", "40%", "建议配置策略")
        st.metric("预计回本", "14.0 年", "可接受")


# =====================================================
# 船队结构分析
# =====================================================
elif page == "船队结构分析":
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("船舶总数", "18 艘", "当前自有船队")
    with c2:
        metric_card("主力吨级", "50000吨级", "数量占比最高")
    with c3:
        metric_card("老旧船舶", "3 艘", "15年以上")
    with c4:
        metric_card("核心保有", "3 艘", "基础供应保障")

    section_title("船队基础数据")
    st.dataframe(fleet_data, use_container_width=True, hide_index=True)

    c1, c2 = st.columns(2)

    with c1:
        section_title("不同吨级船舶数量")
        fig = px.bar(fleet_data, x="吨级", y="数量", text="数量")
        fig.update_layout(
            height=420,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        section_title("年运力贡献结构")
        fig = px.pie(fleet_data, values="年运力贡献/万吨", names="吨级", hole=0.45)
        fig.update_layout(
            height=420,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig, use_container_width=True)

    section_title("重点船舶状态识别")
    st.dataframe(ship_list, use_container_width=True, hide_index=True)


# =====================================================
# 价格预测
# =====================================================
elif page == "价格预测":
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("新造船价格指数", "1008.6", "当前处于中高位")
    with c2:
        metric_card("二手船价格指数", "965.0", "交易价格偏强")
    with c3:
        metric_card("拆船价格指数", "735.0", "退出残值较好")
    with c4:
        metric_card("长租日租金", "22000 美元/天", "外部运力成本偏高")

    section_title("价格预测总览")

    fig_all = px.line(
        price_data,
        x="年份",
        y=["新造船价格指数", "二手船价格指数", "拆船价格指数"],
        markers=True
    )
    fig_all.update_layout(
        height=360,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend_title_text=""
    )
    st.plotly_chart(fig_all, use_container_width=True)

    section_title("分类价格预测")

    tab1, tab2, tab3, tab4 = st.tabs([
        "新造船价格",
        "二手船价格",
        "拆船价格",
        "长租船价格"
    ])

    with tab1:
        c1, c2 = st.columns([1.5, 1])

        with c1:
            fig_new = px.line(
                price_data,
                x="年份",
                y="新造船价格指数",
                markers=True,
                title="新造船价格指数预测"
            )
            fig_new.update_layout(
                height=430,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_new, use_container_width=True)

        with c2:
            section_title("判断说明")
            risk_box("⚠️ 新造船价格指数当前为 1008.6，处于中高位。")
            risk_box("⚠️ 船厂订单与产能偏紧时，新造船交付周期和购置成本可能继续上升。")
            success_box("✅ 若企业存在中长期稳定运输需求，可采用分阶段新造方式补充主力运力。")

            st.dataframe(
                price_data[["年份", "新造船价格指数"]],
                use_container_width=True,
                hide_index=True
            )

    with tab2:
        c1, c2 = st.columns([1.5, 1])

        with c1:
            fig_second = px.line(
                price_data,
                x="年份",
                y="二手船价格指数",
                markers=True,
                title="二手船价格指数预测"
            )
            fig_second.update_layout(
                height=430,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_second, use_container_width=True)

        with c2:
            section_title("判断说明")
            risk_box("⚠️ 二手船价格指数当前为 965.0，仍处于较高区间。")
            success_box("✅ 二手船交付周期短，适合用于快速补充阶段性运力缺口。")
            risk_box("⚠️ 购买二手船时需要重点关注船龄、能效、维修状态和剩余使用寿命。")

            st.dataframe(
                price_data[["年份", "二手船价格指数"]],
                use_container_width=True,
                hide_index=True
            )

    with tab3:
        c1, c2 = st.columns([1.5, 1])

        with c1:
            fig_scrap = px.line(
                price_data,
                x="年份",
                y="拆船价格指数",
                markers=True,
                title="拆船价格指数预测"
            )
            fig_scrap.update_layout(
                height=430,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig_scrap, use_container_width=True)

        with c2:
            section_title("判断说明")
            success_box("✅ 拆船价格指数当前为 735.0，老旧船退出残值相对较好。")
            success_box("✅ 在环保和能效规则趋严背景下，适度退出老旧船具有合理性。")
            risk_box("⚠️ 若拆船价格回落，老旧船退出收益可能下降。")

            st.dataframe(
                price_data[["年份", "拆船价格指数"]],
                use_container_width=True,
                hide_index=True
            )

    with tab4:
        c1, c2 = st.columns([1.5, 1])

        with c1:
            fig_charter = px.line(
                charter_price_data,
                x="年份",
                y=[
                    "23000吨级长租日租金",
                    "35000吨级长租日租金",
                    "50000吨级长租日租金",
                    "65000吨级长租日租金"
                ],
                markers=True,
                title="长租船价格预测"
            )
            fig_charter.update_layout(
                height=430,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                legend_title_text="船型"
            )
            st.plotly_chart(fig_charter, use_container_width=True)

        with c2:
            section_title("判断说明")
            risk_box("⚠️ 长租船价格整体呈上升趋势，外部运力成本压力需要关注。")
            success_box("✅ 长租船可以增强运力弹性，避免一次性购置过多固定资产。")
            risk_box("⚠️ 建议控制长租比例，避免过度依赖外部运力。")

            latest_charter = charter_price_data[charter_price_data["年份"] == 2025][[
                "23000吨级长租日租金",
                "35000吨级长租日租金",
                "50000吨级长租日租金",
                "65000吨级长租日租金"
            ]].T.reset_index()

            latest_charter.columns = ["船型", "2025年预测日租金/美元"]

            st.dataframe(
                latest_charter,
                use_container_width=True,
                hide_index=True
            )

    section_title("价格预测对配置策略的影响")

    st.markdown(
        """
        <span class="tag-orange">新造船价格偏高：不宜一次性大规模下单</span>
        <span class="tag-blue">二手船价格较高但交付快：适合少量补缺</span>
        <span class="tag-green">拆船价格较好：支持老旧船退出</span>
        <span class="tag-orange">长租价格上升：需控制外部运力依赖</span>
        """,
        unsafe_allow_html=True
    )

    risk_box(
        "综合判断：当前价格环境支持“老旧船退出 + 主力船型分阶段新造 + 少量二手船补缺 + 适度长租保持弹性”的组合策略。"
    )


# =====================================================
# 建议配置策略
# =====================================================
elif page == "建议配置策略":
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("推荐策略", "建议配置策略", "系统推荐方案")
    with c2:
        metric_card("维护费下降", "18%", "老旧船退出后")
    with c3:
        metric_card("年利润提升", "40%", "测算结果")
    with c4:
        metric_card("预计回本", "14.0 年", "投资回收周期")

    section_title("建议配置策略明细")
    st.dataframe(suggested_plan_data, use_container_width=True, hide_index=True)

    c1, c2 = st.columns(2)

    with c1:
        section_title("策略效果指标")
        fig = px.bar(strategy_indicator_data, x="指标", y="结果", text="结果")
        fig.update_layout(
            height=390,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        section_title("执行逻辑")
        success_box("✅ 卖出老旧小吨级船舶，降低维护费用和停航风险。")
        success_box("✅ 新造50000吨级船舶，补充中长期主力运力。")
        success_box("✅ 购买35000吨级二手船，快速补充阶段性适配运力。")
        success_box("✅ 长租65000吨级船，增强运力弹性并降低一次性投资压力。")

    section_title("重点船舶更新/退出清单")
    st.dataframe(ship_list, use_container_width=True, hide_index=True)


# =====================================================
# 相关参数一览
# =====================================================
elif page == "相关参数一览":
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("外部参数", f"{len(external_params)} 项", "市场与环境变量")
    with c2:
        metric_card("内部参数", f"{len(internal_params)} 项", "企业经营变量")
    with c3:
        metric_card(
            "利好参数",
            f"{external_params['属性'].eq('利好').sum() + internal_params['属性'].eq('利好').sum()} 项",
            "正向支撑因素"
        )
    with c4:
        metric_card(
            "风险参数",
            f"{external_params['属性'].eq('风险').sum() + internal_params['属性'].eq('风险').sum()} 项",
            "需重点关注因素"
        )

    section_title("相关参数一览")
    risk_box("说明：当前页面为原型系统中的参数展示页。外部参数中的市场数值为参考公开市场口径生成的虚拟示例值，内部参数为模拟经营数据，后续可替换为企业数据库、Excel或API接口数据。")

    tab1, tab2 = st.tabs(["外部参数", "内部参数"])

    with tab1:
        section_title("外部参数")

        external_categories = ["全部"] + list(external_params["数据类别"].drop_duplicates())
        selected_external_category = st.selectbox(
            "筛选外部参数类别",
            external_categories,
            key="external_category_filter"
        )

        if selected_external_category == "全部":
            external_show = external_params.copy()
        else:
            external_show = external_params[external_params["数据类别"] == selected_external_category].copy()

        st.dataframe(style_param_table(external_show), use_container_width=True, hide_index=True)

        c1, c2 = st.columns(2)

        with c1:
            section_title("外部参数属性分布")
            external_count = external_params["属性"].value_counts().reset_index()
            external_count.columns = ["属性", "数量"]
            fig = px.pie(external_count, values="数量", names="属性", hole=0.45)
            fig.update_layout(
                height=360,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig, use_container_width=True)

        with c2:
            section_title("外部风险提示")
            danger_box("❗ 燃油价格、船板价格、融资成本和环保规则是当前外部风险重点。")
            risk_box("⚠️ 新造船价格和船厂订单偏高时，应谨慎推进大规模新造船计划。")
            success_box("✅ BDI、铁矿石运输需求和港口吞吐增长对运力配置形成正向支撑。")

    with tab2:
        section_title("内部参数")

        internal_categories = ["全部"] + list(internal_params["数据类别"].drop_duplicates())
        selected_internal_category = st.selectbox(
            "筛选内部参数类别",
            internal_categories,
            key="internal_category_filter"
        )

        if selected_internal_category == "全部":
            internal_show = internal_params.copy()
        else:
            internal_show = internal_params[internal_params["数据类别"] == selected_internal_category].copy()

        st.dataframe(style_param_table(internal_show), use_container_width=True, hide_index=True)

        c1, c2 = st.columns(2)

        with c1:
            section_title("内部参数属性分布")
            internal_count = internal_params["属性"].value_counts().reset_index()
            internal_count.columns = ["属性", "数量"]
            fig = px.pie(internal_count, values="数量", names="属性", hole=0.45)
            fig.update_layout(
                height=360,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig, use_container_width=True)

        with c2:
            section_title("内部管理提示")
            danger_box("❗ 老旧船舶、运营成本和折旧压力是内部风险重点。")
            risk_box("⚠️ 外部租价偏高时，应控制长期依赖外部运力的比例。")
            success_box("✅ 长协货源、核心航线和稳定年度需求支持自有运力配置。")


# =====================================================
# 风险预警
# =====================================================
elif page == "风险预警":
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("综合风险等级", "中等", "总体可控")
    with c2:
        metric_card("高风险事项", "2 项", "需重点关注")
    with c3:
        metric_card("老旧船舶", "3 艘", "15年以上")
    with c4:
        metric_card("价格风险", "中等", "市场处于中高位")

    section_title("风险预警中心")
    danger_box("❗ 船龄超过15年的船舶存在维护费用快速上升风险，建议列入更新退出候选清单。")
    risk_box("⚠️ 新造船市场价格处于上行周期，建议结合交付周期和长期运力缺口谨慎下单。")
    risk_box("⚠️ 若铁矿石运输需求低于预期，新增运力可能造成阶段性运力冗余。")
    success_box("✅ 建议配置策略在运输保障、维护费下降和投资回收周期之间表现较优。")

    section_title("风险事项列表")
    st.dataframe(risk_data, use_container_width=True, hide_index=True)


# =====================================================
# 决策报告
# =====================================================
elif page == "决策报告":
    fields = build_report_fields()
    chains = build_logic_chains(fields)
    report_markdown = build_report_markdown(fields, chains)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("报告类型", "配置建议", "模板自动生成")
    with c2:
        metric_card("推荐策略", fields["strategy_name"], "基于参数填充")
    with c3:
        metric_card("填充字段", f"{len(fields)} 个", "动态字段")
    with c4:
        metric_card("逻辑链", f"{len(chains)} 条", "自动匹配")

    section_title("报告生成逻辑")

    success_box("✅ 本报告由“预设字段 + 参数判断 + 逻辑链模板”自动生成。后续只要参数值变化，报告内容会自动更新。")
    risk_box("⚠️ 当前仍为原型系统，字段值来源于模拟数据。接入真实数据后，可根据不同市场情景自动生成不同报告。")

    with st.expander("查看本次报告填充字段"):
        fields_df = pd.DataFrame({
            "字段名": list(fields.keys()),
            "字段值": [str(v) for v in fields.values()]
        })
        st.dataframe(fields_df, use_container_width=True, hide_index=True)

    with st.expander("查看本次自动匹配的逻辑链"):
        chain_df = pd.DataFrame({
            "逻辑链": [chain["title"] for chain in chains],
            "决策动作": [chain["action"] for chain in chains],
            "预期效果": [chain["effect"] for chain in chains]
        })
        st.dataframe(chain_df, use_container_width=True, hide_index=True)

    section_title("决策报告正文")

    st.markdown(report_markdown)

    st.download_button(
        label="下载决策报告 TXT",
        data=report_markdown,
        file_name="散货船资产配置智能辅助决策报告.txt",
        mime="text/plain"
    )