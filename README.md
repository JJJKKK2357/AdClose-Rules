# AdClose × AdRules

每天北京时间 03:17 计划同步 [Cats-Team/AdRules](https://github.com/Cats-Team/AdRules) 的 [domain.txt](https://raw.githubusercontent.com/Cats-Team/AdRules/main/domain.txt)。仅转换域名，过滤不兼容条目、去重并按稳定哈希分组。规则归各原作者所有，沿用[各来源许可](https://github.com/Cats-Team/AdRules/blob/script/Source.md)。

## 使用方式（二选一）

- 支持订阅的 AdClose 版本请同时添加下列两个地址。每个订阅源上限为 20 万条，两个分组互补。手机端需启用订阅刷新或手动刷新。
- 手动导入请下载 [block_list.rule](./block_list.rule) 原始文件，在 Block 页面导入。手动导入只追加新条目，不会自动删除失效条目。建议先备份。

```
https://raw.githubusercontent.com/JJJKKK2357/AdClose-Rules/main/domains-1.txt
https://raw.githubusercontent.com/JJJKKK2357/AdClose-Rules/main/domains-2.txt
```

## 维护

将项目放到公开仓库 JJJKKK2357/AdClose-Rules 的 main 分支，保留 .github/workflows。更换仓库时请同步修改上面的地址。Actions → Update AdClose → Run workflow 可手动触发。下载失败、规则数下降超过 20% 或超出导入限制时停止发布，保留上次结果。无变化时不提交。

本地使用 Python 3.9 或更新版本运行 `python3 build.py /path/to/domain.txt`。
