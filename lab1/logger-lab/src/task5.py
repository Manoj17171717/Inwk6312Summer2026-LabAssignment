format=%(asctime)s - %(name)s - %(levelname)s - %(message)s
[handlers]
keys=console,file
[handler_console]
class=StreamHandler
level=DEBUG
formatter=sampleFormatter
args=(sys.stdout,)
[handler_file]
class=FileHandler
level=DEBUG
formatter=sampleFormatter
args=('task5C.log',)
