import sys
# 控制程序
from settings import Settings
import pygame

class AlineInvasion():
    # 管理游戏资源和行为的类
    def __init__(self):
        # 初始化游戏并创建资源
        pygame.init()
        # 启动pygame模块

        self.clock = pygame.time.Clock()
        # 创建时钟

        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.scren_width,self.settings.screen_height))

        # 创建一个窗口，作为对象返回到screen中
        pygame.display.set_caption("Aline Invasion")
        # 设置窗口的标题

        # 设置背景色
        self.bg_color = (230,230,230)
    def run_game(self):
        # 开始游戏主循环
        while(True):
            # 倾听键盘和鼠标
            for event in pygame.event.get():
                # pygame.event.get()表示pygame中有一个事件队列,里面存放着用户操作,获取目前所有发生的事件
                if event.type == pygame.QUIT:
                    # pygame.QUIT表示关闭窗口事件
                    sys.exit()

            # 每次循环时都会重绘屏幕
            self.screen.fill(self.settings.bg_color)
            # 让最近绘制的屏幕可见,将内存中画布的变化转到显示器中
            pygame.display.flip()

            self.clock.tick(60)
            # tick方法的参数就是游戏的帧率

if __name__ =='__main__':
    # 只有在主文件运行时才会执行下面的语句,用其他的文件导入时,不会自动执行
    # 创建游戏实例并且运行游戏
    ai = AlineInvasion()
    ai.run_game()
