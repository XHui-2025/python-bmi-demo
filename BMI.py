def calculate_bmi(weight, height):
    """
    计算BMI指数
    公式：BMI = 体重(kg) / (身高(m))^2
    """
    if height <= 0 or weight <= 0:
        raise ValueError("身高和体重必须大于0")
    return weight / (height ** 2)

def interpret_bmi(bmi):
    """
    解释BMI指数
    根据世界卫生组织标准分类
    """
    if bmi < 18.5:
        return "偏瘦"
    elif 18.5 <= bmi < 24:
        return "正常"
    elif 24 <= bmi < 28:
        return "超重"
    elif 28 <= bmi < 30:
        return "轻度肥胖"
    elif 30 <= bmi < 35:
        return "中度肥胖"
    else:
        return "重度肥胖"

def main():
    print("欢迎使用BMI指数计算器")
    print("=" * 30)
    
    try:
        # 获取用户输入
        weight = float(input("请输入您的体重(kg): "))
        height = float(input("请输入您的身高(m): "))
        
        # 计算BMI
        bmi = calculate_bmi(weight, height)
        
        # 解释结果
        category = interpret_bmi(bmi)
        
        # 显示结果
        print("=" * 30)
        print(f"您的体重: {weight} kg")
        print(f"您的身高: {height} m")
        print(f"您的BMI指数: {bmi:.2f}")
        print(f"BMI分类: {category}")
        print("=" * 30)
        
    except ValueError as e:
        print(f"输入错误: {e}")
    except Exception as e:
        print(f"发生错误: {e}")

if __name__ == "__main__":
    main()