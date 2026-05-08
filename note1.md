<!--
 * @Author: xiaoqufengdi xiaoqufengdi@foxmail.com
 * @Date: 2021-03-27 16:29:10
 * @LastEditors: xiaoqufengdi xiaoqufengdi@foxmail.com
 * @LastEditTime: 2023-09-26 16:17:39
 * @FilePath: \learn-python\note1.md
 * @Description: 这是默认设置,请设置`customMade`, 打开koroFileHeader查看配置 进行设置: https://github.com/OBKoro1/koro1FileHeader/wiki/%E9%85%8D%E7%BD%AE
-->
# python教程
## 简介
>Python是著名的“龟叔”Guido van Rossum在1989年圣诞节期间，为了打发无聊的圣诞节而编写的一个编程语言
+ python  解释性语言（和JS类似）
+ 优点
    + 提供了非常完善的基础代码库 网络、文件、GUI、数据库、文本
    + 有大量的第三方库
    + 跨平台
>许多大型网站就是用Python开发的，例如YouTube、Instagram，还有国内的豆瓣。很多大公司，包括Google、Yahoo等，甚至NASA（美国航空航天局）都大量地使用Python。
    
+ 缺点
    + 运行速度慢
    + 不能加密，明码发布
+ 应用领域
    + 网络应用， 包括网站、后台服务等
    + 日常小工具，脚本任务
    + 把其他语言开发的程序包装起来    

## 安装python
>目前，Python有两个版本，一个是2.x版，一个是3.x版，这两个版本是不兼容的。由于3.x版越来越普及，我们的教程将以最新的Python 3.8版本为基础    
+ 安装[Python 3.8](https://www.python.org/ftp/python/3.8.0/python-3.8.0.exe)
+ 安装过程中注意勾选自动添加环境变量到path（Add Python 3.8 to PATH）, 或者手动添加也行
+ 3.x默认安装路径
C:\Users\17763\AppData\Local\Programs\Python\Python39    
+ 命令行
    + $ python  // 反馈版本信息表示安装成功
    + ‘>>>’ 表示已经在python交互环境中
    + $ exit()   // 退出交互  
    
    
## python 基础
+ 采用缩进
+ ‘#’开头注释
+ 一行一个语句，以冒号结尾时，缩进（没有规定几个空格，默认4个space）的语句视为代码块
+ 大小写敏感（区分大小写）
+ 输入和输出 
    + print() 字符串用逗号隔开后，会输出一个空格
    + input() 定义输入变量 
    
https://www.liaoxuefeng.com/wiki/1016959663602400/1017063826246112

### 数据类型和变量
+ 数据类型
  + 整数
  ```text
    十进制
    十六进制 0x前缀, 0-9，a-f
  ```
  >0xff00，0xa5b4c3d2
  + 浮点数
  ```
  1.23x109就是1.23e9，或者12.3e8，0.000012可以写成1.2e-5
  ```
  + 字符串-单引号或双引号括起来的任意文本

  
