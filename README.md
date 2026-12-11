# 饥困荒野 Boss 速查

[打开速查 Wiki](https://victorhyper.github.io/jkhy-boss-wiki/)

非官方。按首领、别名、物品或抗性查找可核实的掉落、奖励和弱点。支持手机、直接分享首领链接和下载 JSON。网页为单文件，可以下载 index.html 离线查看。

数据来自[应用宝官方安卓包](https://sj.qq.com/appdetail/com.tencent.dontstarve)的包内资源 1.30.1.393（APK 1.30.1.0）。每条记录的中文文案 ID 可用于回查。未确认的掉率、各难度实际倍率、线上热更新数据，均未填写；缺失不代表为 0，也不代表没有该物品或抗性。

- index.html：静态速查网页，内嵌整理数据，浏览器无需额外请求。
- boss-data.json：同一版本的结构化整理记录及来源。
- GitHub Pages：从 main 分支根目录发布。仓库不包含游戏 APK、原始资源或反汇编输出，也不附带任何私有项目资料。

更新整理数据时，编辑 boss-data.json 后运行 python sync_data.py，再一起提交 JSON 和网页。
