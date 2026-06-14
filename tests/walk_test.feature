# tests/walk_test.feature
#
# Gherkin / Cucumber 风格的"测试用例"。
# 运行方式:把狗牵出去遛。CI 暂未集成。
#
# 主要 system-under-test 操作员:Hamburg vom Jinghua-Hundgarten。

Feature: WOOF 手柄在常见场景下保持握感舒适

  Background:
    Given 一根 10mm kernmantle 绳
    And 一件 PETG 打印的三叶草五金件
    And 一只手围在 17–25cm 之间的人手
    And Hamburg vom Jinghua-Hundgarten 作为受试主体

  Scenario: 平稳散步
    Given 狗在闻味,正常前进
    When 用户握住手柄
    Then 活套应松垮挂在手腕
    And 不应有压痕

  Scenario: 突然发现一只松鼠
    Given 狗正在闻味
    When 视野前方 4 米出现松鼠
    And 狗以约 50N 峰值力前冲
    Then 活套应在 0.5s 内收紧贴合手掌
    And 两层绳应在手心互相挤压
    And 绳-绳摩擦自锁应触发
    And 用户握力不应被甩脱
    And 事后掌心不应出现红印

  Scenario: 中途换手
    Given 用户左手握柄已 15 分钟
    When 用户把手柄换到右手
    Then 拆-装动作应在 3 秒内完成
    And 止结应稳留在卡扣槽中

  Scenario: 雨天
    Given 正在下雨
    And 绳子已湿
    When 狗前冲
    Then 摩擦系数应仍在可接受范围
    # 备注:湿 kernmantle 绳-绳摩擦系数变化极小,合规

  Scenario Outline: 不同体重的狗
    Given 一只 <kg> 公斤的狗
    When 狗以全力前冲
    Then 自锁应正常触发,不滑动

    Examples:
      | kg |   # 体型对照
      | 4  |   # 吉娃娃 ~ Hamburg 等级
      | 15 |   # 柴犬
      | 30 |   # 拉布拉多
      | 45 |   # 大型犬上限

  Scenario: 完成遛狗,回家解绑
    Given 已遛完
    When 用户从卡扣抠出止结
    And 手从活套抽出
    Then 整个动作应 ≤ 5 秒
    And 绳子不应缠住门把手 / 钥匙 / 自己的脚


# === 已知尚未覆盖的场景 ===
#
# - 多狗(两只狗各一条绳,两个 WOOF 是否会相互打结)
# - 极端低温(< -10°C 下 PETG 五金件冲击韧性)
# - 用户喝完酒
# - 狗喝完酒
