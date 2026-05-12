# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## GitHub 备份

- **用户名：** sydical
- **Token:** [受保护，请在 GitHub Secret Scanning 页面查看已阻止的秘密]
- **仓库:** https://github.com/sydical/agent-backup.git

**备份命令：**
```bash
git remote add origin https://sydical:<TOKEN>@github.com/sydical/agent-backup.git
git push origin master
```

---

## 飞书文档操作

### 创建文档并转移所有权

**流程：**
1. 创建飞书云文档 (`feishu_doc` action=create)
2. 转移文档所有权给指定用户

**权限转移 API：**
- 权限类型：`docs:permission.member:transfer`
- 目标用户 openid：`ou_1127b89da66ec5f2409936f31bcc0bf5`

**说明：** 创建文档后默认归属 bot，需要转移所有权给实际负责人。

---

Add whatever helps you do your job. This is your cheat sheet.