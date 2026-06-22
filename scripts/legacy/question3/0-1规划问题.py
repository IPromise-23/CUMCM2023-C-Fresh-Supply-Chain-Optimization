import random
import math
import pandas as pd

# 花菜类
def f1(x):
    return -4.131 * x**3 +112.35 * x**2 - 1020.3 * x + 3131.8

# 花叶类
def f2(x):
    return -34.708 * x**2 + 401.27 * x - 994.66

# 辣椒类
def f3(x):
    return -0.563 * x**3 + 14.549 * x**2 - 118.36 * x +342.08

# 茄类
def f4(x):
    return -2.0816 * x**4 + 45.503 * x**3 - 364.95 * x**2 + 1277.7 * x - 1631.5

# 食用菌类
def f5(x):
    return 1.0609 * x **2 -21.054 * x +137.31

# 水生根茎类
def f6(x):
    return 0.1559 * x**2 - 6.3401 * x + 79.703


# 更新新的决策变量范围
a1 = 15.48 # 食用菌
a2 = 2.21  # 花叶
a3 = 5.68  # 花叶
a4 = 2.15  # 花叶
a5 = 4.09  # 花叶
a6 = 4.6   # 花叶
a7 = 3.27  # 花叶
a8 = 3.87   # 花叶
a9 = 3.76   #茄类
a10 = 3.98  # 茄类
a11 = 7.64 # 花菜类
a12 = 10.56 # 水生根茎类
a13 = 9.65  # 花叶类
a14 = 11.49 # 水生根茎类
a15 = 4.67  # 花叶
a16 = 2.73  # 花叶
a17 = 8.63 # 辣椒类
a18 = 9.17  # 水生根茎类
a19 = 8.29  # 花叶
a20 = 5.69  # 水生根茎类
a21 = 2.64  # 花叶
a22 = 3.64 # 食用菌
a23 = 3.26 # 辣椒类
a24 = 16.06  # 水生根茎类
a25 = 7.21 # 茄类
a26 = 2.7 # 花叶
a27 = 3.29 # 花叶
a28 = 2.83 # 花叶
a29 = 4.1 # 花叶
a30 = 1.3 #食用菌
a31 = 2.16 # 辣椒
a32 = 2.73 # 食用菌
a33 = 1.89 # 辣椒
a34 = 2.91 #辣椒
a35 = 3.85 # 辣椒
a36 = 12.04 #辣椒
a37 = 13.47 # 水生
a38 = 2.52# 辣椒
a39 = 4.55 # 茄
a40 = 9.25 #花菜
a41 = 3.41 #食用菌
a42 = 2.94 # 辣椒类
a43 = 12.8 #辣椒类
a44 = 3.13# 食用菌
a45 = 1.5 #花叶类
a46 = 3.35 #茄类
a47 = 18 #水生根茎类
a48 = 1.46 #食用菌
a49 = 1.96 #食用菌


def objective_function(x1, x2, x3, x4, x5, x6, x7, x8, x9, x10,
                       x11, x12, x13, x14, x15, x16, x17, x18, x19, x20,
                       x21, x22, x23, x24, x25, x26, x27, x28, x29, x30,
                       x31, x32, x33, x34, x35, x36, x37, x38, x39, x40,
                       x41, x42, x43, x44, x45, x46, x47, x48, x49):
    shouyif1 = f1(x11) * x1 + f1(x40) * x40
    shouyif2 = f2(x2) * x2 + f2(x3) * x3 + f2(x4) * x4 +f2(x5) * x5 +f2(x6) * x6 + f2(x7) * x7 + f2(x8) * x8 +f2(x13) * x13 + \
               f2(x15) * x15 + f2(x16) * x16 +f2(x19) *x19 +f2(x21)*x21 +f2(x26)*x26+f2(x27)*x27 + \
               f2(x28) * x28 + f2(x29) * x29 + f2(x44) * x44 + f2(x45)*x45
    shouyif3 = f3(x17) * x17 + f3(x23) * x23 + f3(x31) * x31 + f3(x33) * x33 + f3(x34) * x34 + f3(x35) * x35 \
               + f3(x36) * x36 + f3(x38) * x38 + f3(x42) * x42 + f3(x43) * x43
    shouyif4 = f4(x9) * x9 +f4(x10) * x10 + f4(x25) * x25 +f4(x39) * x39 +f4(x46) * x46
    shouyif5 = f5(x1) * x1 + f5(x22) * x22 + f5(x30) * x30 +f5(x32) * x32 + f5(x41) * x41 + f5(x44) * x44 +\
               f5(x48) * x48 +f5(x49) * x49
    shouyif6 = f6(x12) * x12 + f6(x14) * x14 + f6(x18) * x18 + f6(x20) * x20 + f6(x24) * x24 + f6(x37) * x37 +f6(x47)* x47

    chenben =  f1(x11) * a1 + f1(x40) * a40 + f2(x2) * a2 + f2(x3) * a3 + f2(x4) * a4 +f2(x5) * a5 +f2(x6) * a6 + f2(x7) * a7 + f2(x8) * a8 +f2(x13) * a13 + \
               f2(x15) * a15 + f2(x16) * a16 +f2(x19) *a19 +f2(x21)*a21 +f2(x26)*a26+f2(x27)*a27 + \
               f2(x28) * a28 + f2(x29) * a29 + f2(x44) * a44 + f2(x45)*a45 + f3(x17) * a17 + f3(x23) * a23 + f3(x31) * a31 + f3(x33) * a33 + f3(x34) * a34 + f3(x35) * a35 \
               + f3(x36) * a36 + f3(x38) * a38 + f3(x42) * a42 + f3(x43) * a43 \
               + f4(x9) * a9 +f4(x10) * a10 + f4(x25) * a25 +f4(x39) * a39 +f4(x46) * a46 \
               + f5(x1) * a1 + f5(x22) * a22 + f5(x30) * a30 +f5(x32) * a32 + f5(x41) * a41 + f5(x44) * a44 +\
               f5(x48) * a48 +f5(x49) * a49+ f6(x12) * a12 + f6(x14) * a14 + f6(x18) * a18 + f6(x20) * a20 + f6(x24) * a24 + f6(x37) * a37 +f6(x47) * a47


    return -(shouyif1 + shouyif2 + shouyif3 + shouyif4 +shouyif5 + shouyif6 - chenben)


# 定义决策变量数量
num_decision_variables = 49

# 定义要为0的变量数量范围
num_zeros = random.randint(16, 22)

# 更新模拟退火算法的初始解，考虑新的决策变量
def generate_initial_solution():
    initial_solution = [0] * num_decision_variables  # 初始化所有变量为0
    zero_indices = random.sample(range(num_decision_variables), num_zeros)  # 随机选择要设置为0的变量索引

    # 设置选中的变量为0
    for index in zero_indices:
        initial_solution[index] = 0

    # 随机生成其余变量的值
    for i in range(num_decision_variables):
        if i not in zero_indices:
            initial_solution[i] = random.uniform(min_range[i], max_range[i])

    return initial_solution

# 更新模拟退火算法的初始解，考虑新的决策变量
def simulated_annealing():
    # 初始温度和冷却率
    initial_temperature = 1000.0
    cooling_rate = 0.95

    # 初始解
    current_solution = generate_initial_solution()

    # 当前目标值
    current_energy = objective_function(*current_solution)

    # 最低解和最低目标值
    best_solution = current_solution
    best_energy = current_energy

    # 开始模拟退火
    while initial_temperature > 0.01:
        # 随机选择一个邻域解
        neighbor_solution = [
            current_solution[i] + random.uniform(-0.1, 0.1)
            if i in range(num_decision_variables)  # 更新为新的决策变量数量
            else
            current_solution[i]
            for i in range(num_decision_variables)  # 更新为新的决策变量数量
        ]

        # 限制每个变量的解在其指定范围内
        neighbor_solution = [
            max(min_range[i], min(max_range[i], neighbor_solution[i]))
            for i in range(num_decision_variables)
        ]

        # 计算邻域解的目标值
        neighbor_energy = objective_function(*neighbor_solution)

        # 计算目标值差异
        energy_difference = neighbor_energy - current_energy

        # 如果新解更好或按一定概率接受更差的解
        if energy_difference < 0 or random.random() < math.exp(-energy_difference / initial_temperature):
            current_solution = neighbor_solution
            current_energy = neighbor_energy

            # 更新最低解
            if current_energy < best_energy:
                best_solution = current_solution
                best_energy = current_energy

        # 降低温度
        initial_temperature *= cooling_rate

    return best_solution, best_energy

# 程序入口
if __name__ == "__main__":
    MAX_ITERATIONS = 1000  # 设置最大迭代次数
    best_solution, best_energy = None, None

    for _ in range(MAX_ITERATIONS):  # 迭代指定次数
        current_solution, current_energy = simulated_annealing()

        if best_energy is None or current_energy < best_energy:
            best_solution = current_solution
            best_energy = current_energy

    # 输出最低解
    print("最佳解:", best_solution)

    # 计算并输出对应f1(x1), f2(x2), f3(x3), f4(x4), f5(x5), f6(x6), ..., f33(x33)的值
    f1_value = f1(best_solution[0])
    f2_value = f2(best_solution[1])
    f3_value = f3(best_solution[2])
    f4_value = f4(best_solution[3])
    f5_value = f5(best_solution[4])
    f6_value = f6(best_solution[5])
    f7_value = ...  # 添加新的决策变量的子函数值
    f8_value = ...
    # ...

    print("f1(x1)的值:", f1_value)
    print("f2(x2)的值:", f2_value)
    print("f3(x3)的值:", f3_value)
    print("f4(x4)的值:", f4_value)
    print("f5(x5)的值:", f5_value)
    print("f6(x6)的值:", f6_value)
    print("f7(x7)的值:", f7_value)
    print("f8(x8)的值:", f8_value)
    # ...

    # 计算并输出总收益
    total_profit = calculate_category_profit(*best_solution)
    print("总收益:", sum(total_profit))
