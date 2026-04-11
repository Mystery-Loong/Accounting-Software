# accounting software must be have this functions:
# 一. add data with dicts
# {
#     日期:
#     金额:
#     消费类型:_
#     消费项目(一级):
#     消费项目(二级):
#     消费项目(三级):
#     消费等级:
#     账户类型:
#     账户名称:
#     账户余额/欠款
#     预算账户名称:
#     预算账户余额:
# }
# 二. save data in CSV
# 三. display data detail


from datetime import datetime
from decimal import Decimal, getcontext, ROUND_HALF_UP

import csv
import json
import os
import pyinputplus as pyip



def write_data_to_file(file, rows, fieldnames):
    with open(file, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def add_accounting_data():
    data = {}
    #  日期输入
    date_options = ['自动输入今天日期', '手动输入日期']
    date_choice = pyip.inputMenu(
        date_options, numbered=True, prompt="请选择日期输入方式: \n"
        )
    if date_choice == '自动输入今天日期':
        data['日期'] = datetime.today().strftime("%Y-%m-%d")
    if date_choice == '手动输入日期':
        data['日期'] = str(pyip.inputDate("请输入日期(如 2020-04-28): ",
                                         formats=["%Y-%m-%d"]))
    print(data)

    data['金额'] = pyip.inputFloat("请输入金额: ")    # 金额输入
    print(data)

    income_out_options = ['收入', '支出']   # 消费类型选择
    consumption_choice = pyip.inputMenu(income_out_options, numbered=True, 
                                        prompt="请选择消费类型: \n")
    if consumption_choice == '收入':  # 收入及相关项目
        data['消费类型'] = '收入'
        first_level_options = ['职业收入', '资产收入', '其他收入']
        first_level_choice = pyip.inputMenu(
            first_level_options,
            numbered=True,
            prompt="消费项目(一级)请选择: \n"
            )
        if first_level_choice == '职业收入':   # 职业收入
            data['消费项目(一级)'] = first_level_choice
            secondary_options = ['工资奖金', '副业收入']
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '工资奖金':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['工资', '年终奖', '分红', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '副业收入':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['卖宜州特产', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '资产收入':   # 资产收入
            data['消费项目(一级)'] = first_level_choice
            secondary_options = ['理财收益', '资产变现']
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '理财收益':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '套现收入', '信用卡还款入账', '存款利息', '基金收益', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '资产变现':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['二手转卖', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '其他收入':   # 其他收入
            data['消费项目(一级)'] = first_level_choice
            secondary_options = ['偶然收入', '手动输入']
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '偶然收入':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '老婆工作周转回款', '红包', '他人还款', '手动输入', '网购退款'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)

    if consumption_choice == '支出':  # 支出及相关项目
        data['消费类型'] = '支出'
        first_level_options = [
            '居住', '餐饮', '债务生意', '交通出行',
            '购物消费', '子女养育', '休闲娱乐', '人情与医疗', '老婆支出'
            ]
        first_level_choice = pyip.inputMenu(
            first_level_options,
            numbered=True,
            prompt="消费项目(一级)请选择: \n"
            )
        if first_level_choice == '居住':   # 居住
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '住房', '公共事业', '停车'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '住房':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['房租', '物业费', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '公共事业':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['电费', '水费', '燃气费', '手机费', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '停车':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['停车月票费', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '餐饮':   # 餐饮
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '居家餐饮', '外食', '饮品零食'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '居家餐饮':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['买菜', '米面粮油', '水果', '调味品', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '外食':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['工作餐', '外卖', '家庭聚餐', '朋友聚餐', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '饮品零食':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['咖啡奶茶', '零食', '烘培甜品', '酒水饮料', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '债务生意':   # 债务生意
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '债务', '生意'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '债务':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '套现', '套现手续费', '花呗月付账单', '抖音月付账单',
                    '美团月付账单', '信用卡还款', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '生意':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['进货采购', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '交通出行':   # 交通出行
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '公共交通', '私家车'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '公共交通':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['地铁公交', '网约出租车', '共享单车', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '私家车':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '加油', '停车(临时)', '过路费', '保养维修',
                    '电动车充电费', '车险', '违章罚款', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '购物消费':   # 购物消费
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '服饰', '护肤彩妆', '数码电器', '日用百货'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '服饰':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '上衣', '裤装', '裙装', '内衣袜子', '鞋履', '配饰', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '护肤彩妆':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = ['护肤品', '彩妆', '香水', '美容工具', '手动输入']
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '数码电器':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '手机', '电脑/平板', '小家电', '配件', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '日用百货':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '纸品/清洁', '洗护用品', '家居杂货', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '子女教育':   # 子女教育
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '基础养育', '教育投入'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '基础养育':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '奶粉/辅食', '尿裤/湿巾', '童装/鞋帽', '玩具/绘本', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '教育投入':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '幼儿园/学费', '兴趣班/辅导班', '书籍/教辅', '文具/手工', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '休闲娱乐':   # 休闲娱乐
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '精神娱乐', '兴趣爱好', '旅游度假'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '精神娱乐':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '电影/演出', '视频会员', '音乐会员', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '兴趣爱好':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '运动健身', '户外装备', '摄影器材', '手办/潮玩', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '旅游度假':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '机票/火车票', '酒店住宿', '景点门票', '旅行购物', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '人情与医疗':   # 人情与医疗
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '人情往来', '健康医疗'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '人情往来':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '结婚随礼', '生日礼物', '请客吃饭(非家庭)', '红包支出', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '健康医疗':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '门诊挂号', '药品购买', '体检/疫苗', '牙科/眼科',
                     '住院医疗', '保健品', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
        if first_level_choice == '老婆支出':   # 老婆支出
            data["消费项目(一级)"] = first_level_choice
            secondary_options = [
                '老婆消费', '老婆工作支出'
                ]
            secondary_choice = pyip.inputMenu(
                secondary_options,
                numbered=True,
                prompt="消费项目(二级)请选择: \n"
                )
            if secondary_choice == '老婆消费':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '老婆消费', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            if secondary_choice == '老婆工作支出':
                data['消费项目(二级)'] = secondary_choice
                three_level_options = [
                    '需要回款的支出', '不需要回款的支出', '手动输入'
                    ]
                three_level_choice = pyip.inputMenu(
                    three_level_options,
                    numbered=True,
                    prompt="消费项目(三级)请选择: \n"
                    )
                if three_level_choice == '手动输入':
                    data["消费项目(三级)"] = input("请输入三级明细: ")
                else:
                    data["消费项目(三级)"] = three_level_choice
            print(data)
      
    # 消费等级
    expense_level_options = [
        '固定消费', '生活必要', '品质与娱乐', '意外支出', '老婆自由支出', '无'
        ]
    expense_level_choice = pyip.inputMenu(
        expense_level_options, numbered=True, prompt="消费等级请选择: \n"
        )
    data['消费等级'] = expense_level_choice

    # 付款账户及相关
    account_system_options = ['现金账户', '金融账户', '负债账户']
    account_system_choice = pyip.inputMenu(
        account_system_options, numbered=True, prompt="请选择账户类型: \n"
        )
    if account_system_choice == '现金账户':  # 现金账户
        data['账户类型'] = account_system_choice
        account_type_options = ['钱包']
        account_type_choice = pyip.inputMenu(
            account_type_options, numbered=True, prompt="请选择付款账户: \n"
            )
        data['账户名称'] = account_type_choice
    if account_system_choice == '金融账户':  # 金融账户
        data['账户类型'] = account_system_choice
        account_type_options = [
            '民生银行储蓄卡', '招商银行储蓄卡', '交通银行储蓄卡', '微信钱包', '支付宝'
            ]
        account_type_choice = pyip.inputMenu(
            account_type_options, numbered=True, prompt="请选择付款账户: \n"
            )
        data['账户名称'] = account_type_choice
    if account_system_choice == '负债账户':  # 负债账户
        data['账户类型'] = account_system_choice
        account_type_options = [
            '招商银行信用卡', '中信银行信用卡', '平安银行信用卡','广发银行信用卡',
            '华夏银行信用卡', '浙商银行信用卡', '花呗', '民生银行信用卡'
            ]
        account_type_choice = pyip.inputMenu(
            account_type_options, numbered=True, prompt="请选择付款账户: \n"
            )
        data['账户名称'] = account_type_choice
    
    # 预算账户及相关
    allocation_account_options = [
        '固定必要账户', '生活必要账户', '老婆消费账户',
        '品质提升账户', '购物消费账户', '跟预算无关'
        ]
    allocation_account_choice = pyip.inputMenu(
        allocation_account_options, numbered=True, prompt="请选择预算账户: \n"
        )
    if allocation_account_choice == '固定必要账户':
        data['预算账户名称'] = allocation_account_choice
    if allocation_account_choice == '生活必要账户':
        data['预算账户名称'] = allocation_account_choice
    if allocation_account_choice == '老婆消费账户':
        data['预算账户名称'] = allocation_account_choice
    if allocation_account_choice == '品质提升账户':
        data['预算账户名称'] = allocation_account_choice
    if allocation_account_choice == '购物消费账户':
        data['预算账户名称'] = allocation_account_choice
    if allocation_account_choice == '跟预算无关':
        data['预算账户名称'] = ''
    print(data)
    confirm = pyip.inputYesNo(prompt="请核对数据是否正确: ")
    if confirm == 'no':
        return
 
    money = update_account_amount_data(data)
    print(money)
    data["账户余额/欠款"] = money[0]
    data['预算账户余额'] = money[1]
    accounting_data_save(data)
    print(data)

def add_credit_data():
    data_credit = {}
    data_borrowing = {}
    data_handing_fee = {}
    credit_account_list = [
            '招商银行信用卡', '中信银行信用卡', '平安银行信用卡','广发银行信用卡',
            '华夏银行信用卡', '浙商银行信用卡', '花呗', '民生银行信用卡'
            ]
    borrowing_account_list = [
            '民生银行储蓄卡', '招商银行储蓄卡', '交通银行储蓄卡', '微信钱包', '支付宝'
            ]
    #  日期输入
    date_options = ['自动输入今天日期', '手动输入日期']
    date_choice = pyip.inputMenu(
        date_options, numbered=True, prompt="请选择日期输入方式: \n"
        )
    if date_choice == '自动输入今天日期':
        date = datetime.today().strftime("%Y-%m-%d")
    if date_choice == '手动输入日期':
        date = str(pyip.inputDate("请输入日期(如 2020-04-28): ", formats=["%Y-%m-%d"]))

    # 选择借出账户
    credit_account = pyip.inputMenu(
        credit_account_list, numbered=True, prompt='请选择借款账户: \n'
        )
    credit_amount = input("请输入借款金额: \n")
    # 选择借入账户
    borrowing_account = pyip.inputMenu(
        borrowing_account_list, numbered=True, prompt='请选择借入账户: \n'
        )
    borrowing_amount = input('请输入到账金额: \n')

    # 借出数据
    data_credit = {
        '日期': date,
        '金额': credit_amount,
        '消费类型': '支出',
        '消费项目(一级)': '债务生意',
        '消费项目(二级)': '债务',
        '消费项目(三级)': '套现',
        '消费等级': '固定消费',
        '账户类型': '负债账户',
        '账户名称': credit_account,
        '预算账户名称': '跟预算无关'
    }
    money = update_account_amount_data(data_credit)
    print(money)
    data_credit["账户余额/欠款"] = money[0]
    data_credit['预算账户余额'] = money[1]
    accounting_data_save(data_credit)
    print("借出数据信息: ")
    print(data_credit)

    # 借入数据
    data_borrowing = {
        '日期': date,
        '金额': borrowing_amount,
        '消费类型': '收入',
        '消费项目(一级)': '资产收入',
        '消费项目(二级)': '理财收益',
        '消费项目(三级)': '套现收入',
        '消费等级': '无',
        '账户类型': '金融账户',
        '账户名称': borrowing_account,
        '预算账户名称': '跟预算无关'
    }
    money = update_account_amount_data(data_borrowing)
    print(money)
    data_borrowing["账户余额/欠款"] = money[0]
    data_borrowing['预算账户余额'] = money[1]
    accounting_data_save(data_borrowing)
    print("借入数据信息: ")
    print(data_borrowing)

    # 服务费数据
    data_handing_fee = {
        '日期': date,
        '金额': str(Decimal(credit_amount) - Decimal(borrowing_amount)),
        '消费类型': '支出',
        '消费项目(一级)': '债务生意',
        '消费项目(二级)': '债务',
        '消费项目(三级)': '套现手续费',
        '消费等级': '固定消费',
        '账户类型': '',
        '账户名称': '',
        '预算账户名称': '固定必要账户'
    }
    money = update_account_amount_data(data_handing_fee)
    print(money)
    data_handing_fee["账户余额/欠款"] = money[0]
    data_handing_fee['预算账户余额'] = money[1]
    accounting_data_save(data_handing_fee)
    print("手续费数据信息: ")
    print(data_handing_fee)

def add_transfer_data():  # transfer function
    transfer_account_list = [
            '民生银行储蓄卡', '招商银行储蓄卡', '交通银行储蓄卡', '微信钱包', '支付宝',
            ]
    #  日期输入
    date_options = ['自动输入今天日期', '手动输入日期']
    date_choice = pyip.inputMenu(
        date_options, numbered=True, prompt="请选择日期输入方式: \n"
        )
    if date_choice == '自动输入今天日期':
        date = datetime.today().strftime("%Y-%m-%d")
    if date_choice == '手动输入日期':
        date = str(pyip.inputDate("请输入日期(如 2020-04-28): ", formats=["%Y-%m-%d"]))

    # 选择转出账户
    transfer_out_account = pyip.inputMenu(
        transfer_account_list, numbered=True, prompt='请选择转出账户: \n'
        )
    # 选择转入账户
    transfer_into_account = pyip.inputMenu(
        transfer_account_list, numbered=True, prompt='请选择转入账户: \n'
        )
    transfer_amount = input('请输入转账金额: \n')
    # 转出信息
    data_transfer_out = {
        '日期': date,
        '金额': transfer_amount,
        '消费类型': '支出',
        '消费项目(一级)': '金融',
        '消费项目(二级)': '转账',
        '消费项目(三级)': '转出',
        '消费等级': '转账',
        '账户类型': '金融账户',
        '账户名称': transfer_out_account,
        '预算账户名称': ''
    }
    money = update_account_amount_data(data_transfer_out)
    print(money)
    data_transfer_out["账户余额/欠款"] = money[0]
    data_transfer_out['预算账户余额'] = money[1]
    accounting_data_save(data_transfer_out)
    print("转出数据信息: ")
    print(data_transfer_out)
    # 转入信息
    data_transfer_into = {
        '日期': date,
        '金额': transfer_amount,
        '消费类型': '收入',
        '消费项目(一级)': '金融',
        '消费项目(二级)': '转账',
        '消费项目(三级)': '转入',
        '消费等级': '转账',
        '账户类型': '金融账户',
        '账户名称': transfer_into_account,
        '预算账户名称': ''
    }
    money = update_account_amount_data(data_transfer_into)
    print(money)
    data_transfer_into["账户余额/欠款"] = money[0]
    data_transfer_into['预算账户余额'] = money[1]
    accounting_data_save(data_transfer_into)
    print("转入数据信息: ")
    print(data_transfer_into)

def delete_accounting_data():
    rows = []
    allocation_rows = []
    number = 1
    with open("accounting-detail-datas.csv", "r", encoding="utf-8") as f: #显示数据列表
        reader = csv.DictReader(f)
        for row in reader:
            print(row)
    delete_accounting_data_number = input("请输入要删除数据的序号: ")
    with open("accounting-detail-datas.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:  # 加回被删数据的金额回到原来的账户中
            if row["序号"] == delete_accounting_data_number:
                account_rows = []
                with open("account-datas.csv", "r", encoding="utf-8") as f:
                    account_reader = csv.DictReader(f)
                    for account_row in account_reader:
                        if account_row["账户名称"] == row["账户名称"]:
                            if account_row["账户类型"] == "负债账户" and row["消费类型"] == "支出":
                                account_row["欠款"] = format((Decimal(account_row['欠款'])\
                                                             + Decimal(row["金额"])), '.2f')
                                account_row["可用额度"] = format((Decimal(account_row["信用额度"])\
                                                               + Decimal(account_row["欠款"])), '.2f')
                            if account_row["账户类型"] == "负债账户" and row["消费类型"] == "收入":
                                account_row["欠款"] = format((Decimal(account_row['欠款'])\
                                                             - Decimal(row["金额"])), '.2f')
                                account_row["可用额度"] = format((Decimal(account_row["信用额度"])\
                                                               + Decimal(account_row["欠款"])), '.2f')
                            if (account_row["账户类型"] == "现金账户" or account_row["账户类型"] == "金融账户") \
                                and row["消费类型"] == "支出":
                                account_row["余额"] = format((Decimal(account_row["余额"])\
                                                             + Decimal(row["金额"])), '.2f')
                            if (account_row["账户类型"] == "现金账户" or account_row["账户类型"] == "金融账户") \
                                and row["消费类型"] == "收入":
                                account_row["余额"] = format((Decimal(account_row["余额"])\
                                                             - Decimal(row["金额"])), '.2f')
                        account_rows.append(account_row)
                write_data_to_file(
                    "account-datas.csv", account_rows, account_reader.fieldnames
                    )
                allocation_account_name = row['预算账户名称']
                amount = row['金额']
                in_out_type = row['消费类型']
                continue
            rows.append(row)
        for row in rows:
            row["序号"] = number
            number += 1
    write_data_to_file("accounting-detail-datas.csv", rows, reader.fieldnames)
    with open("account-datas.csv", "r", encoding="utf-8") as f:
        allocation_reader = csv.DictReader(f)
        for row in allocation_reader:
            if row['账户名称'] == allocation_account_name and in_out_type == "支出":
                row["余额"] = format((Decimal(row["余额"]) + Decimal(amount)), '.2f')
            if row['账户名称'] == allocation_account_name and in_out_type == "收入":
                row["余额"] = format((Decimal(row["余额"]) - Decimal(amount)), '.2f')
            allocation_rows.append(row)
    write_data_to_file(
        "account-datas.csv", allocation_rows, allocation_reader.fieldnames
        )

def display_accounting_data():
    date = input("请输入要显示数据的日期(2026-03-23): ")
    with open("accounting-detail-datas.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not date:
            for row in reader:
                print(row)
        else:
            for row in reader:
                if row["日期"] == date:
                    print(row)

def accounting_data_save(data):   # 保存记账数据函数
    rows = []
    datas = []
    datas.append(data)
    fieldnames = [
        '序号', '日期', '金额', '消费类型', '消费项目(一级)',
        '消费项目(二级)', '消费项目(三级)', '消费等级', '账户类型', '账户名称',
        '账户余额/欠款', '预算账户名称', '预算账户余额'
        ]
    file_path = 'accounting-detail-datas.csv'
    file_exists = os.path.isfile(file_path) and os.path.getsize(file_path) > 0
    if file_exists:
        with open("accounting-detail-datas.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row["序号"])
            data["序号"] = int(rows[-1]) + 1
    with open("accounting-detail-datas.csv", "a", newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
            data["序号"] = 1
        writer.writerows(datas)

def update_account_amount_data(data):  # 更新账户金额数据函数
    rows = []
    money = []
    money1 = ''
    money2 = ''
    if data["账户类型"] == "现金账户" or data["账户类型"] == "金融账户":
        if data["消费类型"]  == "支出":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["账户名称"] == data["账户名称"]:
                        row["余额"] = format((Decimal(row["余额"]) - Decimal(data["金额"])), '.2f')
                        money1 = row["余额"]
                    if row['账户名称'] == data['预算账户名称']:
                        row['余额'] = format((Decimal(row["余额"]) - Decimal(data["金额"])), '.2f')
                        money2 = row['余额']
                    rows.append(row)
        if data["消费类型"]  == "收入":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["账户名称"] == data["账户名称"]:
                        row["余额"] = format((Decimal(row["余额"]) + Decimal(data["金额"])), '.2f')
                        money1 = row["余额"]
                    if row['账户名称'] == data['预算账户名称']:
                        row['余额'] = format((Decimal(row["余额"]) + Decimal(data["金额"])), '.2f')
                        money2 = row['余额']
                    rows.append(row)
        write_data_to_file("account-datas.csv", rows, reader.fieldnames)
    if data["账户类型"] == "负债账户":
        if data["消费类型"] == "支出":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["账户名称"] == data["账户名称"]:
                        row["可用额度"] = format((Decimal(row["可用额度"]) - Decimal(data["金额"])), '.2f') 
                        row["欠款"] = format((Decimal(row["可用额度"]) - Decimal(row["信用额度"])), '.2f')
                        money1 = row["欠款"]
                    if row['账户名称'] == data['预算账户名称']:
                        row['余额'] = format((Decimal(row["余额"]) - Decimal(data["金额"])), '.2f')
                        money2 = row['余额']
                    rows.append(row)
        if data["消费类型"] == "收入":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["账户名称"] == data["账户名称"]:
                        row["可用额度"] = format((Decimal(row["可用额度"]) + Decimal(data["金额"])), '.2f') 
                        row["欠款"] = format((Decimal(row["可用额度"]) - Decimal(row["信用额度"])), '.2f')
                        money1 = row["欠款"]
                    if row['账户名称'] == data['预算账户名称']:
                        row['余额'] = format((Decimal(row["余额"]) + Decimal(data["金额"])), '.2f')
                        money2 = row['余额']
                    rows.append(row)
        write_data_to_file("account-datas.csv", rows, reader.fieldnames)
    if (not data["账户类型"]) and data['预算账户名称']:
        if data["消费类型"]  == "支出":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row['账户名称'] == data['预算账户名称']:
                        row['余额'] = format((Decimal(row["余额"]) - Decimal(data["金额"])), '.2f')
                        money2 = row['余额']
                    rows.append(row)
        if data["消费类型"]  == "收入":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row['账户名称'] == data['预算账户名称']:
                        row['余额'] = format((Decimal(row["余额"]) + Decimal(data["金额"])), '.2f')
                        money2 = row['余额']
                    rows.append(row)
        write_data_to_file("account-datas.csv", rows, reader.fieldnames)

    money.append(money1)
    money.append(money2)
    return money

#   账户管理结构--字典列表  现金/金融/负债账户保存在CSV文件
#   现金/金融/负债账户
#   {"账户名称": "招商银行", "余额": aa, "欠款": aa, "可用额度":bb, "信用额度":cc}
def add_account():   # 添加账户函数
    account = {}
    account_type_options = ['现金账户', '金融账户', '负债账户', '预算账户']
    account_type_choice = pyip.inputMenu(
        account_type_options, numbered=True, prompt="请输入你的选择: \n"
        )
    if account_type_choice == '现金账户':
        account_name = input("请输入账户名称: ")
        account_balance = Decimal(input("请输入账户余额: "))
        account["账户名称"] = account_name
        account["账户类型"] = account_type_choice
        account["余额"] = account_balance
        account_save(account)
    if account_type_choice == '金融账户':
        account_name = input("请输入账户名称: ")
        account_balance = Decimal(input("请输入账户余额: "))
        account["账户名称"] = account_name
        account["账户类型"] = account_type_choice
        account["余额"] = account_balance
        account_save(account)
    if account_type_choice == '负债账户':
        credit_card_name = input("请输入账户名称: ")
        credit_card_balance = Decimal(input("请输入账户欠款: "))
        credit_card_limit = Decimal(input("请输入账户额度: "))
        account["账户名称"] = credit_card_name
        account["账户类型"] = account_type_choice
        account["欠款"] = credit_card_balance
        account["可用额度"] = format((credit_card_limit - credit_card_balance), '.2f')
        account["信用额度"] = credit_card_limit
        account_save(account)
    if account_type_choice == '预算账户':
        account_name = input("请输入账户名称: ")
        account_balance = Decimal(input("请输入账户余额: "))
        account["账户名称"] = account_name
        account["账户类型"] = account_type_choice
        account["余额"] = account_balance
        account_save(account)

def edit_account():
    rows = []
    display_account()
    edit_account_name = input("请输入要修改的账户名称")
    with open("account-datas.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["账户名称"] == edit_account_name:
                row["账户名称"] = input("请输入新的账户名称: ")
                row["余额"] = input("请输入新的余额: ")
                row["欠款"] = input("请输入新的欠款: ")
                row["可用额度"] = input("请输入新的可用额度: ")
                row["信用额度"] = input("请输入新的信用额度: ")
                row["账户类型"] = input("请输入新的账户类型(现金账户/金融账户/负债账户): ")
            rows.append(row)
    write_data_to_file("account-datas.csv", rows, reader.fieldnames)

def delete_account():
    rows = []
    display_account()
    delete_account_name = input("请输入要删除的账户名称")
    with open("account-datas.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["账户名称"] != delete_account_name:
                rows.append(row)
    write_data_to_file("account-datas.csv", rows, reader.fieldnames)

def display_account():
    with open("account-datas.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(row)

def account_save(account):  # 保存现金/金融/负债账户数据到CSV 的功能函数
    accounts = []
    accounts.append(account)
    fieldnames = ['账户名称', '余额', '欠款', '可用额度', '信用额度', '账户类型']
    file_path = 'account-datas.csv'
    file_exists = os.path.isfile(file_path) and os.path.getsize(file_path) > 0
    with open("account-datas.csv", "a", newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerows(accounts)


while True:
    function_list = ['记账管理', '账户管理', '退出']
    choice = pyip.inputMenu(
        function_list, numbered=True, prompt="功能列表: \n"
        )
    if choice == '记账管理':
        accounting_function_list = [
            '记录数据', '借贷数据', '转账数据', '删除数据', '显示数据'
            ]
        accounting_function_choice = pyip.inputMenu(
            accounting_function_list, numbered=True, prompt="记账功能列表: \n")
        if accounting_function_choice == '记录数据':
            add_accounting_data()
        if accounting_function_choice == '借贷数据':
            add_credit_data()
        if accounting_function_choice == '转账数据':
            add_transfer_data()
        if accounting_function_choice == '删除数据':
            delete_accounting_data()
        if accounting_function_choice == '显示数据':
            display_accounting_data()
    if choice == '账户管理':
        account_manage_function_list = [
            '添加账户', '编辑账户', '删除账户', '显示账户'
        ]
        account_choice = pyip.inputMenu(
            account_manage_function_list,
            numbered=True,
            prompt="账户管理功能列表: \n"
                                        )
        if account_choice == '添加账户':    
            add_account()
        if account_choice == '编辑账户':
            edit_account()
        if account_choice == '删除账户':
            delete_account()
        if account_choice == '显示账户':
            display_account()
    if choice == '退出':
        break