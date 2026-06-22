import random
from scipy.optimize import dual_annealing
def mubiaohanshu(x):
    # 将x分解成各个变量
    x1, x2, x4, x6, x7, x9, \
    x11, x12, x15, x16, x17, x18, x19, x20, \
    x21, x23, x24, x25, x26, x27, x28, x29, \
    x31, x33, x35, x37, x38, x40, \
    x41, x45, x47, x48, x49 = x

    # 计算目标函数值
    shouyif1 = f1(x11) * x1 + f1(x40) * x40
    shouyif2 = f2(x2) * x2 + f2(x4) * x4 + f2(x6) * x6 + f2(x7) * x7 + \
               f2(x15) * x15 + f2(x16) * x16 + f2(x19) * x19 + f2(x21) * x21 + f2(x26) * x26 + f2(x27) * x27 + \
               f2(x28) * x28 + f2(x29) * x29 + f2(x45) * x45
    shouyif3 = f3(x17) * x17 + f3(x23) * x23 + f3(x31) * x31 + f3(x33) * x33 +  f3(x35) * x35 \
               +  f3(x38) * x38
    shouyif4 = f4(x9) * x9 +  f4(x25) * x25
    shouyif5 = f5(x1) * x1 + f5(x41) * x41 +\
               f5(x48) * x48 + f5(x49) * x49
    shouyif6 = f6(x12) * x12 + f6(x18) * x18 + f6(x20) * x20 + f6(x24) * x24 + f6(x37) * x37 + f6(
        x47) * x47

    chenben = f1(x11) * a1 + f1(x40) * a40 + f2(x2) * a2  + f2(x4) * a4 + f2(x6) * a6 + f2(
        x7) * a7 + \
              f2(x15) * a15 + f2(x16) * a16 + f2(x19) * a19 + f2(x21) * a21 + f2(x26) * a26 + f2(x27) * a27 + \
              f2(x28) * a28 + f2(x29) * a29 + f2(x45) * a45 + f3(x17) * a17 + f3(x23) * a23 + f3(
        x31) * a31 + f3(x33) * a33 + f3(x35) * a35 \
              + f3(x38) * a38 + \
              + f4(x9) * a9 +  f4(x25) * a25  + f5(x1) * a1 +\
        f5(x41) * a41  + \
            f5(x48) * a48 + f5(x49) * a49 + f6(x12) * a12 +  f6(x18) * a18 + f6(x20) * a20 + f6(
        x24) * a24 + f6(x37) * a37 + f6(x47) * a47

    # 添加约束条件，fx值必须大于2.5
    fx_values = [f1(x11), f2(x2), f2(x4), f2(x6), f2(x7), f3(x17), f3(x23), f3(x31), f4(x9), f4(x25), f5(x1), f5(x41), f5(x48), f5(x49), f6(x12), f6(x18), f6(x20), f6(x24), f6(x37), f6(x47)]
    constraints = [fx - 2.5 for fx in fx_values]

    return -(shouyif1 + shouyif2 + shouyif3 + shouyif4 + shouyif5 + shouyif6 - chenben) + sum(constraints)

# 定义各个函数
def f1(x):
    return -4.131 * x**3 +112.35 * x**2 - 1020.3 * x + 3131.8

def f2(x):
    return -34.708 * x**2 + 401.27 * x - 994.66

def f3(x):
    return -0.563 * x**3 + 14.549 * x**2 - 118.36 * x +342.08

def f4(x):
    return -2.0816 * x**4 + 45.503 * x**3 - 364.95 * x**2 + 1277.7 * x - 1631.5

def f5(x):
    return 1.0609 * x **2 -21.054 * x +137.31

def f6(x):
    return 0.1559 * x**2 - 6.3401 * x + 79.703

# 定义a值
a1 = 15.48
a2 = 2.21
a4 = 2.15
a6 = 4.6
a7 = 3.27
a9 = 3.76
a11 = 7.64
a12 = 10.56
a15 = 4.67
a16 = 2.73
a17 = 8.63
a18 = 9.17
a19 = 8.29
a20 = 5.69
a21 = 2.64
a23 = 3.26
a24 = 16.06
a25 = 7.21
a26 = 2.7
a27 = 3.29
a28 = 2.83
a29 = 4.1
a31 = 2.16
a33 = 1.89
a35 = 3.85
a37 = 13.47
a38 = 2.52
a40 = 9.25
a41 = 3.41
a45 = 1.5
a47 = 18
a48 = 1.46
a49 = 1.96

# 创建决策变量的上下限范围
variable_bounds = [(a, 1.5*a) for a in [a1, a2, a4, a6, a7, a9, a11, a12, a15, a16, a17, a18, a19, a20, a21, a23, a24, a25, a26, a27, a28, a29, a31, a33, a35, a37, a38, a40, a41, a45, a47, a48, a49]]

# 设置初始猜测值
initial_guess = [random.uniform(a, 1.5*a) for a in [a1, a2, a4, a6, a7, a9, a11, a12, a15, a16, a17, a18, a19, a20, a21, a23, a24, a25, a26, a27, a28, a29, a31, a33, a35, a37, a38, a40, a41, a45, a47, a48, a49]]

# 使用模拟退火算法进行优化
result = dual_annealing(mubiaohanshu, bounds=variable_bounds, x0=initial_guess)

# 打印最优解
print("最优解决策变量值:", result.x)
print("最优目标函数值:", -result.fun)

# 计算并打印决策变量的fx值
fx_values = [f1(result.x[6]), f2(result.x[1]), f2(result.x[2]), f2(result.x[3]), f2(result.x[4]), f3(result.x[10]), f3(result.x[15]), f3(result.x[24]), f4(result.x[5]), f4(result.x[18]), f5(result.x[0]), f5(result.x[29]), f5(result.x[30]), f5(result.x[31]), f6(result.x[7]), f6(result.x[8]), f6(result.x[9]), f6(result.x[11]), f6(result.x[12]), f6(result.x[13]), f1(result.x[5]), f1(result.x[25]), f2(result.x[7]), f2(result.x[9]), f2(result.x[25]), f2(result.x[26]), f2(result.x[27]), f2(result.x[28]), f2(result.x[29]), f3(result.x[6]), f3(result.x[14]), f3(result.x[22]), f3(result.x[24]), f3(result.x[26])]
print("决策变量的fx值:", fx_values)
