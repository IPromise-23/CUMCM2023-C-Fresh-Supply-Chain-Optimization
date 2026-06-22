import random
import math

# 不同品类的批发价
a2 = 3.58 # 花叶类
a1 = 8.841669078   # 花菜类
a3 = 4.193145391  # 辣椒类
a4 = 4.986751587  # 茄类
a5 = 3.92792886  # 食用菌类
a6 = 15.59681515  # 水生根茎类

# 目标函数
def szy(x1, x2, x3, x4, x5, x6):
    shouyi = ffff1(x1) * x1 + ffff2(x2) * x2 + ffff3(x3) * x3 + ffff4(x4) * x4 + ffff5(x5) * x5 + ffff6(x6) * x6  # 计算总销售额
    chenben = x1 * a1 + x2 * a2 + x3 * a3 + x4 * a4 + x5 * a5 + x6 * a6  # 计算总成本
    return -(shouyi - chenben)

# 计算不同品类的收益
def c_c_p(x1, x2, x3, x4, x5, x6):
    p1 = ffff1(x1) * x1
    p2 = ffff2(x2) * x2
    p3 = ffff3(x3) * x3
    p4 = ffff4(x4) * x4
    p5 = ffff5(x5) * x5
    p6 = ffff6(x6) * x6
    return p1, p2, p3, p4, p5, p6
# 花菜类
def ffff1(x):
    return -4.131 * x**3 +112.35 * x**2 - 1020.3 * x + 3131.8

# 花叶类
def ffff2(x):
    return -34.708 * x**2 + 401.27 * x - 994.66

# 辣椒类
def ffff3(x):
    return -0.563 * x**3 + 14.549 * x**2 - 118.36 * x +342.08

# 茄类
def ffff4(x):
    return -2.0816 * x**4 + 45.503 * x**3 - 364.95 * x**2 + 1277.7 * x - 1631.5

# 食用菌类
def ffff5(x):
    return 1.0609 * x **2 -21.054 * x +137.31

# 水生根茎类
def ffff6(x):
    return 0.1559 * x**2 - 6.3401 * x + 79.703

# 模拟退火算法
def monituihuo():

    sqd = 1000.0  # 初始的温度
    wjs = 0.95  # 冷却率

    # 初始解
    chushijie = [
        random.uniform(a1, 10),
        random.uniform(a2, 6),
        random.uniform(a3, 8),
        random.uniform(a4, 10),
        random.uniform(a5, 10),
        random.uniform(a6, 20)
    ]  # 指定初始解的范围

    # 当前目标值
    mubiaohanshuzhi = szy(*chushijie)

    # 最佳解和最佳目标值
    b_s = chushijie
    b_e = mubiaohanshuzhi

    # 开始模拟退火
    while sqd > 0.01:
        # 随机产生一相邻解
        neighbor_solution = [
            chushijie[i] + random.uniform(-0.1, 0.1)
            if i == 0 else
            chushijie[i] + random.uniform(-0.1, 0.1)
            if i == 1 else
            chushijie[i] + random.uniform(-0.1, 0.1)
            if i == 2 else
            chushijie[i] + random.uniform(-0.1, 0.1)
            if i == 3 else
            chushijie[i] + random.uniform(-0.1, 0.1)
            if i == 4 else
            chushijie[i] + random.uniform(-0.1, 0.1)
            for i in range(6)
        ]

        # 限制解的范围
        neighbor_solution = [
            max(8.7396, min(20, neighbor_solution[0])),  # (8.7396,20)
            max(3.57, min(8, neighbor_solution[1])),     # (3.57,8)
            max(4.0997, min(20, neighbor_solution[2])),  # (4.0997,20)
            max(5.0548, min(20, neighbor_solution[3])),  # (5.0548,20)
            max(4.21, min(10, neighbor_solution[4])),    # (4.21 ,10)
            max(16.19, min(20, neighbor_solution[5]))    # (16.19,20)
        ]

        # 计算邻解的目标值
        neighbor_energy = szy(*neighbor_solution)

        # 计算目标值与邻解的差异
        energy_difference = neighbor_energy - mubiaohanshuzhi

        # 如果新解更好或按一定概率接受更差的解
        if energy_difference < 0 or random.random() < math.exp(-energy_difference / sqd):
            chushijie = neighbor_solution
            mubiaohanshuzhi = neighbor_energy

            # 更新最佳解
            if mubiaohanshuzhi < b_e:
                b_s = chushijie
                b_e = mubiaohanshuzhi

        # 模拟退火的温度 温度的降低
        sqd *= wjs

    return b_s, b_e


if __name__ == "__main__":
    MAX_ITERATIONS = 1000  # 设置最大的迭代系数是1000字
    b_s, b_e = None, None

    for _ in range(MAX_ITERATIONS):  # 迭代次数
        chushijie, mubiaohanshuzhi = monituihuo()

        if b_e is None or mubiaohanshuzhi < b_e:
            b_s = chushijie
            b_e = mubiaohanshuzhi
    print("最优解:", b_s)
    print("最优目标值:", -b_e)  # 因为目标函数是要最小化的，所以取相反数

    # 输出最优解
    print("最优解:", b_s)

    # 计算并输出对应f1(x1), f2(x2), f3(x3), f4(x4), f5(x5), f6(x6)的值
    f1_value = ffff1(b_s[0])
    f2_value = ffff2(b_s[1])
    f3_value = ffff3(b_s[2])
    f4_value = ffff4(b_s[3])
    f5_value = ffff5(b_s[4])
    f6_value = ffff6(b_s[5])

    # 输出对应的销售量
    print("f1(x1)的值:", f1_value)
    print("f2(x2)的值:", f2_value)
    print("f3(x3)的值:", f3_value)
    print("f4(x4)的值:", f4_value)
    print("f5(x5)的值:", f5_value)
    print("f6(x6)的值:", f6_value)











