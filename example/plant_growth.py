"""
Example: 两盆植物的对照实验
固定条件：阳光=6小时，土壤=普通园土
唯一变量：每日浇水量
对照组：每天1单位水
实验组：每天5单位水
测量函数：模拟7天后的株高和综合得分
"""
FIXED_PARAMS = {
    "sunlight_hours": 6,
    "soil_type": "loam",
}
VARIABLE_NAME = "water_per_day"
CONTROL_VALUE = 1
TREATMENT_VALUE = 5

def MEASURE_FN(sunlight_hours, soil_type, water_per_day):
    # 模拟非常简单的生长公式
    soil_factor = 1.2 if soil_type == "loam" else 0.8
    height = (sunlight_hours * 0.5 + water_per_day * 2.0) * soil_factor
    score = min(100, height * 5)
    return {
        "height": round(height, 1),
        "score": round(score, 0),
    }
