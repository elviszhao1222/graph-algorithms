import matplotlib.pyplot as plt

class PIDController:
    def __init__(self, kp, ki, kd, setpoint):
        """
        PID控制器初始化。

        参数:
        kp (float): 比例增益。
        ki (float): 积分增益。
        kd (float): 微分增益。
        setpoint (float): 目标值。
        """
        self.kp = kp  # 比例增益
        self.ki = ki  # 积分增益
        self.kd = kd  # 微分增益
        self.setpoint = setpoint  # 目标值
        self.prev_error = 0  # 上一次误差
        self.integral = 0  # 积分值

    def update(self, measured_value, dt):
        """
        更新PID控制器的输出。

        参数:
        measured_value (float): 测量值。
        dt (float): 时间步长。

        返回值:
        float: PID控制器的输出。
        """
        error = self.setpoint - measured_value  # 计算误差
        self.integral += error * dt  # 更新积分值
        derivative = (error - self.prev_error) / dt  # 计算微分值
        self.prev_error = error  # 更新上一次误差

        # PID公式
        output = self.kp * error + self.ki * self.integral + self.kd * derivative
        return output


class Environment:
    def __init__(self):
        """
        模拟环境初始化。
        """
        self.temperature = 20.0  # 初始温度
        self.external_influence = 0.0  # 外部影响

    def update(self, heating_power):
        """
        更新环境状态。

        参数:
        heating_power (float): 加热功率。

        返回值:
        float: 新的温度值。
        """
        # 温度变化模型
        self.temperature += heating_power - self.external_influence
        return self.temperature


# PID控制参数
kp = 1.0
ki = 0.1
kd = 0.01
setpoint = 25.0  # 目标温度

pid = PIDController(kp, ki, kd, setpoint)  # 创建PID控制器
env = Environment()  # 创建环境

# 记录数据
time_steps = 100
temperature_history = []
output_history = []
dt = 1  # 时间步长

for _ in range(time_steps):
    measured_value = env.temperature  # 获取测量值
    output = pid.update(measured_value, dt)  # 更新PID输出
    temperature = env.update(output)  # 更新环境温度

    # 保存数据用于可视化
    temperature_history.append(temperature)
    output_history.append(output)

# 可视化结果
plt.figure(figsize=(10, 5))
plt.plot(temperature_history, label='Temperature')
plt.axhline(y=setpoint, color='r', linestyle='--', label='Setpoint')
plt.title('PID Control Simulation')
plt.xlabel('Time steps')
plt.ylabel('Temperature')
plt.legend()
plt.grid()
plt.show()

print(f'Final temperature: {temperature_history[-1]}, Final PID output: {output_history[-1]}')
