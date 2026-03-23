# accounting software must be have this functions:
# 一. add data with dicts
# {
#     日期:
#     金额:
#     消费类型:_
#     消费项目:
#     消费等级:
#     账户:
# }
# 二. save data in CSV
# 三. display data detail


from datetime import datetime
from decimal import Decimal, getcontext, ROUND_HALF_UP

import csv
import json
import os

def add_accounting_data():
    data = {}
    print("日期输入方式: 1.自动输入今天日期 2.手动输入")    # 日期输入
    date_choice = int(input("请输入你的选择: "))
    if date_choice == 1:
        data['日期'] = datetime.today().strftime("%Y-%m-%d")
    if date_choice == 2:
        data['日期'] = input("请输入日期(如:2020-04-28)")
    print(data)

    data['金额'] = Decimal(input("请输入金额: "))     # 金额输入
    print(data)

    print("消费类型: 1.收入  2.支出")   # 收支输入
    consumption_choice = int(input("请输入你的选择: "))
    if consumption_choice == 1:  # 收入及相关项目
        data['消费类型'] = '收入'
        bigIncome = ['主动收入', '偶然收入']
        print("收入大类: 0.主动收入 1.偶然收入")
        bigIncome_choice = int(input("请输入你的选择: "))
        if bigIncome_choice == 0:   # 主动收入
            data['消费项目'] = bigIncome[bigIncome_choice]
            littleIncome = ['工资', '兼职', '副业', '年终奖', '分红', '转账', \
                            '套现', '信用卡还款', '花呗还款']
            print("收入小类: 0.工资 1.兼职 2.副业 3.年终奖 4.分红 5.转账 6.套现 7.信用卡还款 8.花呗还款")
            littleIncome_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleIncome[littleIncome_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigIncome_choice == 1:   # 偶然收入
            data['消费项目'] = bigIncome[bigIncome_choice]
            littleIncome = ['红包', '二手闲置', '礼金', '老婆周转回款', '网购退款', '其他']
            print("收入小类: 0.红包 1.二手闲置 2.礼金 3.老婆周转回款 4.网购退款 5.其他")
            littleIncome_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleIncome[littleIncome_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)

    if consumption_choice == 2:  # 支出及相关项目
        data['消费类型'] = '支出'
        bigExpense = ['居住生活', '日常饮食', '穿衣打扮', '交通出行', '学习提升',
                      '子女教育', '医疗健康', '休闲娱乐', '人情社交', '金融与债务', '老婆支出', '其他支出']
        print("支出大类: 0.居住生活 1.日常饮食 2.穿衣打扮 3.交通出行 4.学习提升 5.子女教育 " \
        "6.医疗健康 7.休闲娱乐 8.人情社交 9.金融与债务 10.老婆支出 11.其他支出")
        bigExpense_choice = int(input("请输入你的选择: "))
        if bigExpense_choice == 0:   # 居住生活
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['房租', '物业费', '水电燃气', '网络通讯', '家电家具', '其他']
            print("支出小类: 0.房租 1.物业费 2.水电燃气 3.网络通讯 4.家电家具 5.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 1:   # 日常饮食
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['买菜/食材', '日常用品', '在外餐饮', '零食水果', '其他']
            print("支出小类: 0.买菜/食材 1.日常用品 2.在外餐饮 3.零食水果 4.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 2:   # 穿衣打扮
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['服装', '鞋包', '美容护肤', '理发造型', '其他']
            print("支出小类: 0.服装 1.鞋包 2.美容护肤 3.理发造型 4.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 3:   # 交通出行
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['公共交通', '打车/网约车', '燃油费', '停车费', '过路费', 
                             '车辆保养和维修', '保险/税费', '电动自行车充电费', '共享单车', '其他']
            print("支出小类: 0.公共交通 1.打车/网约车 2.燃油费 3.停车费 4.过路费 5.车辆保养和维修 " \
            "6.保险/税费 7.电动自行车充电费 8.共享单车 9.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 4:   # 学习提升
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['购书/资料', '知识付费', '考证/培训', '兴趣培养', '其他']
            print("支出小类: 0.购书/资料 1.知识付费 2.考证/培训 3.兴趣培养 4.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 5:   # 子女教育
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['学费/保育费', '学习资料/用品', '兴趣班/补习班', '玩具/绘本', '母婴用品', '其他']
            print("支出小类: 0.学费/保育费 1.学习资料/用品 2.兴趣班/补习班 3.玩具/绘本 4.母婴用品 5.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 6:   # 医疗健康
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['门诊/医疗', '保健品', '体检', '保险', '锻炼健身', '其他']
            print("支出小类: 0.门诊/医疗 1.保健品 2.体检 3.保险 4.锻炼健身 5.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 7:   # 休闲娱乐
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['电影/演出', '旅行度假', '游戏/充值', '宠物', '其他']
            print("支出小类: 0.电影/演出 1.旅行度假 2.游戏/充值 3.宠物 4.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 8:   # 人情社交
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['赡养父母', '红包礼金', '礼品鲜花', '请客聚餐', '其他']
            print("支出小类: 0.赡养父母 1.红包礼金 2.礼品鲜花 3.请客聚餐 4.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 9:   # 金融与债务
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['信用卡还款', '花呗/美团还款', '套现', '套现手续费', '转账', '分期账单', '其他']
            print("支出小类: 0.信用卡还款 1.花呗/美团还款 2.套现 3.套现手续费 4.转账 5.分期账单 6.其他")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 10:   # 老婆支出
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['老婆可支配支出', '老婆工作支出']
            print("支出小类: 0.老婆可支配支出 1.老婆工作支出")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)
        if bigExpense_choice == 11:   # 其他支出
            data['消费项目'] = bigExpense[bigExpense_choice]
            littleExpense = ['杂项']
            print("支出小类: 0.杂项")
            littleExpense_choice = int(input("请输入你的选择: "))
            data['消费项目'] += '-' + littleExpense[littleExpense_choice]
            print(data)
            note_input = input("请输入备注: ")
            data['消费项目'] += '-' + note_input
            print(data)

    print("支出等级: 0.固定消费 1.生活必要 2.品质与娱乐 3.意外支出 4.老婆自由支出 5.无")   # 消费等级
    expense_level = ['固定消费', '生活必要', '品质与娱乐', '意外支出', '老婆自由支出', '无']
    expense_level_choice = int(input("请输入你的选择: "))
    data['消费等级'] = expense_level[expense_level_choice]

    print("账户体系: 0.现金账户 1.金融账户 2.负债账户")     # 付款账户选择
    account_system = ['现金账户', '金融账户', '负债账户']
    account_system_choice = int(input("请输入你的选择: "))
    if account_system_choice == 0:  # 现金账户
        data['账户类型'] = account_system[account_system_choice]
        print("账户名称: 0.钱包")
        account_type = ['钱包']
        account_type_choice = int(input("请输入你的选择: "))
        data['账户名称'] = account_type[account_type_choice]
    if account_system_choice == 1:  # 金融账户
        data['账户类型'] = account_system[account_system_choice]
        print("账户名称: 0.民生银行储蓄卡 1.招商银行储蓄卡 2.交通银行储蓄卡 3.微信钱包 4.支付宝")
        account_type = ['民生银行储蓄卡', '招商银行储蓄卡', '交通银行储蓄卡', '微信钱包', '支付宝']
        account_type_choice = int(input("请输入你的选择: "))
        data['账户名称'] = account_type[account_type_choice]
    if account_system_choice == 2:  # 负债账户
        data['账户类型'] = account_system[account_system_choice]
        print("账户名称: 0.招商银行信用卡 1.中信银行信用卡 2.平安银行信用卡 3.广发银行信用卡" \
        " 4.华夏银行信用卡 5.浙商银行信用卡 6.花呗 7.民生银行信用卡")
        account_type = ['招商银行信用卡', '中信银行信用卡', '平安银行信用卡','广发银行信用卡',
                        '华夏银行信用卡', '浙商银行信用卡', '花呗', '民生银行信用卡']
        account_type_choice = int(input("请输入你的选择: "))
        data['账户名称'] = account_type[account_type_choice]
    print(data)
    print("数据是否正确: ")
    confirm = input("请输入你的选择(y 或 n): ")
    if confirm == 'n':
        return
 
    money = update_account_amount_data(data)
    data["账户余额/欠款"] = money
    accounting_data_save(data)
    print(data)

def delete_accounting_data():
    rows = []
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
                with open("account-datas.csv", "w", encoding="utf-8") as f:
                    account_writer = csv.DictWriter(f, fieldnames=account_reader.fieldnames)
                    account_writer.writeheader()
                    account_writer.writerows(account_rows)
                continue
            rows.append(row)
        for row in rows:
            row["序号"] = number
            number += 1
    with open("accounting-detail-datas.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(rows)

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
    fieldnames = ['序号', '日期', '金额', '消费类型',
                '消费项目', '消费等级', '账户类型', '账户名称', '账户余额/欠款']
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
    if data["账户类型"] == "现金账户" or data["账户类型"] == "金融账户":
        if data["消费类型"]  == "支出":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["账户名称"] == data["账户名称"]:
                        row["余额"] = format((Decimal(row["余额"]) - Decimal(data["金额"])), '.2f')
                        money = row["余额"]
                    rows.append(row)
        if data["消费类型"]  == "收入":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["账户名称"] == data["账户名称"]:
                        row["余额"] = format((Decimal(row["余额"]) + Decimal(data["金额"])), '.2f')
                        money = row["余额"]
                    rows.append(row)
        with open("account-datas.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=reader.fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    if data["账户类型"] == "负债账户":
        if data["消费类型"] == "支出":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["账户名称"] == data["账户名称"]:
                        row["可用额度"] = format((Decimal(row["可用额度"]) - Decimal(data["金额"])), '.2f') 
                        row["欠款"] = format((Decimal(row["可用额度"]) - Decimal(row["信用额度"])), '.2f')
                        money = row["欠款"]
                    rows.append(row)
        if data["消费类型"] == "收入":
            with open("account-datas.csv", "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["账户名称"] == data["账户名称"]:
                        row["可用额度"] = format((Decimal(row["可用额度"]) + Decimal(data["金额"])), '.2f') 
                        row["欠款"] = format((Decimal(row["可用额度"]) - Decimal(row["信用额度"])), '.2f')
                        money = row["欠款"]
                    rows.append(row)
        with open("account-datas.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=reader.fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    return money

#   账户管理结构--字典列表  现金/金融/负债账户保存在CSV文件
#   现金/金融/负债账户
#   {"账户名称": "招商银行", "余额": aa, "欠款": aa, "可用额度":bb, "信用额度":cc}
def add_account():   # 添加账户函数
    account = {}
    print("账户类型: 0.现金账户 1.金融账户 2.负债账户")
    account_type = ['现金账户', '金融账户', '负债账户']
    account_type_choice = int(input("请输入你的选择: "))
    if account_type_choice == 0:
        account_name = input("请输入账户名称: ")
        account_balance = Decimal(input("请输入账户余额: "))
        account["账户名称"] = account_name
        account["账户类型"] = account_type[account_type_choice]
        account["余额"] = account_balance
        account_save(account)
    if account_type_choice == 1:
        account_name = input("请输入账户名称: ")
        account_balance = Decimal(input("请输入账户余额: "))
        account["账户名称"] = account_name
        account["账户类型"] = account_type[account_type_choice]
        account["余额"] = account_balance
        account_save(account)
    if account_type_choice == 2:
        credit_card_name = input("请输入账户名称: ")
        credit_card_balance = Decimal(input("请输入账户欠款: "))
        credit_card_limit = Decimal(input("请输入账户额度: "))
        account["账户名称"] = credit_card_name
        account["账户类型"] = account_type[account_type_choice]
        account["欠款"] = credit_card_balance
        account["可用额度"] = format((credit_card_limit - credit_card_balance), '.2f')
        account["信用额度"] = credit_card_limit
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
    with open("account-datas.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def delete_account():
    rows = []
    display_account()
    delete_account_name = input("请输入要删除的账户名称")
    with open("account-datas.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["账户名称"] != delete_account_name:
                rows.append(row)
    with open("account-datas.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(rows)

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
    print("功能列表:")
    print("\t1. 记账管理")
    print("\t2. 账户管理")
    print("\t3. 退出")
    choice = int(input("请输入你的选择: "))
    if choice == 1:
        print("记账功能列表:")
        print("\t1.记录数据")
        print("\t2.删除数据")
        print("\t3.显示数据")
        accounting_data_choice = int(input("请输入你的选择: "))
        if accounting_data_choice == 1:
            add_accounting_data()
        if accounting_data_choice == 2:
            delete_accounting_data()
        if accounting_data_choice == 3:
            display_accounting_data()
    if choice == 2:
        print("账户管理功能列表:")
        print("\t1.添加账户")
        print("\t2.编辑账户")
        print("\t3.删除账户")
        print("\t4.显示账户")
        account_choice = int(input("请输入你的选择: "))
        if account_choice == 1:     # 添加账户
            add_account()
        if account_choice == 2:
            edit_account()
        if account_choice == 3:
            delete_account()
        if account_choice == 4:
            display_account()
    if choice == 3:
        break