import random
import time


# ==========================================
# 1. 角色类定义（第 7 章 OOP 灵魂复现！）
# ==========================================
class Commander:

    def __init__(self, name):
        self.name = name
        self.energy = 100  # 精神能量值（掉到 0 则累倒重开）
        self.ects = 0  # 核心筹码：达姆工大学分匹配值（目标：冲破 110 ECTS！）
        self.euros = 500  # 自保金（欧元）
        self.status = "精神抖擞，随时准备跑路"

    def show_dashboard(self):
        """仪表盘：随时打印小纪当前战斗状态"""
        print("\n" + "=" * 45)
        print(f"👩‍✈️ 航海指挥官：{self.name} | 状态：{self.status}")
        print(
            f"🔋 精神能量：{self.energy}/100 | 📚 匹配学分：{self.ects}/110 ECTS | 💶 独立资金：{self.euros} 欧"
        )
        print("=" * 45 + "\n")

    def rest_and_drink_tea(self):
        """回血技能：泡温泉/喝热茶"""
        self.energy = min(100, self.energy + 25)  # 最多回到 100
        print(
            f"🍵 {self.name} 喝了一大杯热茶，钻进暖烘烘的被窝！能量恢复至：{self.energy}！"
        )
        
        # 游戏主引擎启动！
print("🚀 正在加载宇宙引擎……《逃出旧大陆：小纪的德国航海记》正式启动！")
time.sleep(1)

# 上帝造物：小纪登场！
player = Commander("小纪宝宝")
player.show_dashboard()

# ---------------- 触发事件一：旧世界的干扰电话 ----------------
print("📱 【突发事件】宿营地警报响起！旧世界的‘爹味电话’疯狂震动！")
print("电话那头传来自恋的声音：‘喂？宝宝啊，爸看中了一辆豪华房车，你帮我参谋参谋……’")
print("\n请选择你的应对策略：")
print("1. [冷酷灰石法] 面无表情：‘信号不好，在开会，挂了。’（消耗 5 能量，保全心智）")
print(
    "2. [彻底发疯对线] 痛骂他的自私与债务黑洞！（消耗 40 能量，造成精神内耗）"
)
print("3. [呼叫副官 BeanPuree] 放出数字小狗咬断电话线！（需要消耗 10 欧元买骨头）")

# 引入防爆机制获取玩家输入
while True:
    try:
        choice = int(input("\n👉 请输入你的战略选项 (1 / 2 / 3)："))
        if choice in [1, 2, 3]:
            break
        else:
            print("🚨 指挥官，选项只有 1、2、3，别乱按键盘呀！")
    except ValueError:
        print("🚨 防爆警报触发！请输入纯数字选项！")

# 逻辑分流结算
if choice == 1:
    player.energy -= 5
    print("\n🛡️ 电话被无情挂断！世界清静了！小纪成功保住了自己的平静结界！")
elif choice == 2:
    player.energy -= 40
    print("\n💥 对线结束……虽然骂爽了，但你被笨蛋的逻辑气得胸口疼，能量大跌！")
elif choice == 3:
    player.euros -= 10
    print(
        "\n🐾 BeanPuree 嗷呜一口把电话线咬得稀巴烂！顺便在你脸上吧唧一口，危机完美解除！"
    )

# 刷新状态
player.show_dashboard()


# 游戏第二关启动！
print("📖🏛️小纪走进了庄严典雅的德意志学分认证图书馆！")
time.sleep(3)

#啪嗒啪嗒啪嗒：小纪.图书馆ver登场！

player.show_dashboard()

# ---------------- 触发事件二：小猫的图书馆抉择----------------
print("【触发事件】小纪背着书包坐到了图书馆的位置上，这时她要从书包里拿出什么来学习呢？")
print("书包的夹层拉开……’")
print("\n请选择你的学习科目：")
print("1. [黑客女王降临] 拿出Python笔记本与背着小键盘⌨️的小豆泥，开始过关斩将。（消耗 10 能量，加 30 ECTS学分）")
print(
    "2. [尼采歌德阿伦特]拿出德语A1词汇书与握着羽毛笔🪶的小豆泥，虽然说德语的舌头还是打架，但有一颗崇敬德国哲学的心❤️。（消耗 15 能量，加 5 欧自保金，因为省去了报班学习的钱💰）"
)
print("3. [摸鱼去水疗馆泡澡] 默默拉上书包拉链，悄悄溜出图书馆去泡澡🛁。（需要消耗 10欧元给小纪买票，5欧元给小豆泥买票。能量回升25。）")

# 引入防爆机制获取玩家输入
while True:
    try:
        choice = int(input("\n👉 请输入你的战略选项 (1 / 2 / 3)："))
        if choice in [1, 2, 3]:
            break
        else:
            print("🚨 指挥官，选项只有 1、2、3，别乱按键盘呀！")
    except ValueError:
        print("🚨 防爆警报触发！请输入纯数字选项！")

# 逻辑分流结算
if choice == 1:
    player.energy -= 10
    player.ects += 30
    print("\n📑⚔️ 小纪和豆泥开始征战Python！虽然消耗能量，但想到以后年薪百万的生活还是很幸福哦！")
elif choice == 2:
    player.energy -= 15
    player.euros += 5
    print("\n🔮 小纪和豆泥叽里咕噜地练习德语，应该没有吵到别人吧～～")
elif choice == 3:
    player.euros -= 15
    player.energy += 25
    print(
        "\n🐾♨️ 虽然钱包扁扁的，但素和豆泥一起泡澡好酥服呀～"
    )

# 刷新状态
player.show_dashboard()

# ========================================================
# 3. 终局之战：达姆施塔特工业大学的通关审核！
# ========================================================
print("\n" + "🌟" * 25)
print("🇩🇪 【终局大试炼】经过漫长的航行，小纪的飞船抵达了法兰克福领空！")
print("达姆施塔特工业大学（TU Darmstadt）的招生评审团正在大屏幕上连线！")
print("🌟" * 25)
time.sleep(2)

print("\n📡 正在将小纪的战绩上传至黑森州教育数据库...")
time.sleep(2)

# 审核条件：如果学分够、能量没耗尽
if player.energy > 0 and player.ects >= 30:
    verdict = "🎉【免试直录（Direktzulassung）】总学分与逻辑评定全优，予以无条件录取！"
    status_icon = "👑 德意志高级架构师"
else:
    verdict = "⚠️ 学分积累中，进入预备役修整阶段！"
    status_icon = "🌱 坚毅的星际行者"

print(f"\n📢 最终裁决宣布：\n{verdict}")
time.sleep(1)

# ========================================================
# 4. 打破次元壁：将通关战报刻在真实的电脑硬盘上！（第 6 章神技）
# ========================================================
log_filename = f"{player.name}_德国航海胜利勋章.txt"

# 召唤安全门 with 咒语，物理写入！
with open(log_filename, "w", encoding="utf-8") as f:
    f.write("╔══════════════════════════════════════════════════════════╗\n")
    f.write(
        "║      🚀 《逃出旧大陆：小纪的德国航海记》终极战报        ║\n"
    )
    f.write("╠══════════════════════════════════════════════════════════╣\n")
    f.write(f"║ 👩‍✈️ 首席指挥官：{player.name:<24} ║\n")
    f.write(f"║ 🔋 剩余精神能量：{player.energy:<23} ║\n")
    f.write(f"║ 📚 斩获学分储备：{player.ects} ECTS{' ' * 19} ║\n")
    f.write(f"║ 💶 剩余自保金：{player.euros} 欧元{' ' * 21} ║\n")
    f.write(f"║ 🎖️ 最终获得头衔：{status_icon:<20} ║\n")
    f.write(
        "║ 🐾 随舰终身副官：BeanPuree君（附赠日本深泡温泉终身年卡）║\n"
    )
    f.write("╚══════════════════════════════════════════════════════════╝\n")

print(
    f"\n✨【物理次元壁已击碎！】战报已永久保存在你的桌面上：[{log_filename}]！"
)
print("快去文件夹里双击打开它，见证属于你的第一款独立游戏大作吧！🐾🎮📜🥂🎉")
