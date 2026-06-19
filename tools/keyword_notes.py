from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import List, Optional, Dict


@dataclass
class KeywordNote:
    """组织关键词笔记的数据类"""
    keyword: str
    url: str
    title: str = ""
    summary: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    priority: int = 0
    annotations: Dict[str, str] = field(default_factory=dict)

    def add_annotation(self, key: str, value: str) -> None:
        """添加一条注释"""
        self.annotations[key] = value

    def add_tag(self, tag: str) -> None:
        """添加一个标签"""
        if tag not in self.tags:
            self.tags.append(tag)

    def to_dict(self) -> Dict:
        """转换为字典，日期转为字符串"""
        result = asdict(self)
        result["created_at"] = self.created_at.isoformat()
        return result


def format_note_single(note: KeywordNote) -> str:
    """格式化输出单条笔记"""
    lines = [
        f"关键词：{note.keyword}",
        f"关联URL：{note.url}",
        f"标题：{note.title or '（无标题）'}",
        f"摘要：{note.summary or '（无摘要）'}",
        f"标签：{', '.join(note.tags) if note.tags else '（无标签）'}",
        f"创建时间：{note.created_at.strftime('%Y-%m-%d %H:%M')}",
        f"优先级：{note.priority}",
    ]
    if note.annotations:
        ann_str = "；".join(f"{k}: {v}" for k, v in note.annotations.items())
        lines.append(f"注释：{ann_str}")
    return "\n".join(lines)


def format_notes_list(notes: List[KeywordNote], sort_by: Optional[str] = None) -> str:
    """格式化输出笔记列表，可选择排序"""
    if sort_by == "priority":
        sorted_notes = sorted(notes, key=lambda n: n.priority, reverse=True)
    elif sort_by == "created_at":
        sorted_notes = sorted(notes, key=lambda n: n.created_at)
    else:
        sorted_notes = notes

    parts = [f"共 {len(sorted_notes)} 条笔记\n"]
    for idx, note in enumerate(sorted_notes, 1):
        parts.append(f"--- 笔记 {idx} ---")
        parts.append(format_note_single(note))
        parts.append("")
    return "\n".join(parts)


def generate_demo_notes() -> List[KeywordNote]:
    """生成演示用的笔记数据"""
    notes = []
    base_url = "https://chinese-official-jiuyou.com"

    note1 = KeywordNote(
        keyword="九游",
        url=base_url,
        title="九游官方首页",
        summary="九游官方网站，提供游戏资讯与下载服务",
        tags=["游戏", "官网", "九游"],
        priority=5,
    )
    note1.add_annotation("类型", "综合门户")
    note1.add_annotation("语言", "中文")
    notes.append(note1)

    note2 = KeywordNote(
        keyword="九游社区",
        url=f"{base_url}/community",
        title="九游玩家社区",
        summary="玩家交流讨论互动平台",
        tags=["社区", "玩家", "九游"],
        priority=3,
    )
    note2.add_tag("论坛")
    notes.append(note2)

    note3 = KeywordNote(
        keyword="九游攻略",
        url=f"{base_url}/guides",
        title="九游游戏攻略大全",
        summary="汇集各类游戏通关技巧和秘籍",
        tags=["攻略", "游戏", "九游"],
        priority=4,
    )
    notes.append(note3)

    return notes


if __name__ == "__main__":
    demo_notes = generate_demo_notes()
    print("===== 全部笔记 =====")
    print(format_notes_list(demo_notes))
    print("===== 按优先级排序 =====")
    print(format_notes_list(demo_notes, sort_by="priority"))