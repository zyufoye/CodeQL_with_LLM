import datetime
import os 

class Logger:
    def __init__(self, logdir):
        self.logdir = logdir
        os.makedirs(self.logdir, exist_ok=True)
        # Windows文件名不支持冒号，修改时间格式
        t = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self._logfile = os.path.join(self.logdir, f"log_{t}.txt")

    def log(self, message, logtype="info", phase="", no_new_line=False, printonly=False):
        message=str(message)
        if len(phase) > 0:
            phase=f" [{phase}]"
        t=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        s=f"[{logtype.upper()}] [{t}]{phase} {message}"
        if no_new_line:
            print(s, end="")
        else:
            print(s)
        if not printonly:
            # 确保使用 utf-8 编码，防止中文乱码
            with open(self._logfile, 'a', encoding='utf-8') as f:
                f.write(s)
                f.write("\n")

    def info(self, message, phase="", no_new_line=False):
        self.log(message, "info", phase, no_new_line=no_new_line)

    def error(self, message, phase=""):
        self.log(message, "error", phase)

    def print(self, message, end=None):
        print(message, end=end)

if __name__ == "__main__":
    print("=== 开始测试 Logger 类 ===")
    
    # 1. 初始化
    print("\n--- 测试 1: 初始化 ---")
    log_dir = "test_logs"
    logger = Logger(log_dir)
    print(f"Logger 初始化完成，日志目录: {logger.logdir}")
    print(f"日志文件路径: {logger._logfile}")

    # 2. 测试 info 方法
    print("\n--- 测试 2: info 方法 ---")
    logger.info("这是一个普通信息", phase="初始化阶段")
    logger.info("这是另一个信息，没有 phase")

    # 3. 测试 error 方法
    print("\n--- 测试 3: error 方法 ---")
    logger.error("这是一个错误信息", phase="数据处理")

    # 4. 测试 log 方法 (自定义类型)
    print("\n--- 测试 4: log 方法 (自定义类型) ---")
    logger.log("这是一个警告信息", logtype="warning", phase="检查阶段")

    # 5. 测试 no_new_line (不换行)
    print("\n--- 测试 5: no_new_line (不换行) ---")
    logger.info("开始加载进度...", phase="加载", no_new_line=True)
    import time
    time.sleep(0.5)
    logger.print(" 50% ", end="")
    time.sleep(0.5)
    logger.print(" 100% 完成!")
    # 为了后续输出美观，手动换行
    print() 

    # 6. 测试 printonly (只打印不写文件)
    print("\n--- 测试 6: printonly (只打印不写文件) ---")
    logger.log("这条信息只会在控制台显示，不会写入文件", printonly=True)

    print("\n=== 测试完成 ===")
    print(f"请检查目录 {os.path.abspath(log_dir)} 下的日志文件内容。")

