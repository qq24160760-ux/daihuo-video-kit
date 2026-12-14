"""Core generation logic: turn product details into a production sheet."""

from __future__ import annotations

from dataclasses import dataclass, field

SEGMENT_SECONDS = 10

NEGATIVE_PROMPT = (
    "变形的手指, 多余的手指, 产品瓶身变形, 标签文字乱码, 人物换脸, "
    "服装变化, 背景跳变, 卡通风格, 过度磨皮, 夸张表情"
)

BASE_STYLE = (
    "真实场景, 真实人物, 自然表情, 竖屏9:16, 明亮的室内自然光, "
    "人物半身出镜, 手持产品靠近镜头, 动作自然连贯"
)


@dataclass
class Product:
    name: str
    points: list[str]
    scene: str = "明亮的室内"
    audience: str = "普通消费者"
    seconds: int = 30

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("product name is required")
        if not self.points:
            raise ValueError("at least one selling point is required")
        if self.seconds not in (15, 30, 45, 60):
            raise ValueError("seconds must be one of 15, 30, 45, 60")


@dataclass
class Segment:
    index: int
    role: str
    visual: str
    line: str
    prompt: str


@dataclass
class ProductionSheet:
    product: Product
    hook: str
    segments: list[Segment] = field(default_factory=list)
    checklist: list[str] = field(default_factory=list)


def _segment_count(seconds: int) -> int:
    return max(2, round(seconds / SEGMENT_SECONDS))


def build_sheet(product: Product) -> ProductionSheet:
    points = product.points
    hook = f"还在为{product.name}发愁？{points[0]}，看完这条你就懂了。"
    count = _segment_count(product.seconds)
    segments: list[Segment] = []

    roles: list[tuple[str, str, str]] = [
        (
            "钩子",
            f"人物在{product.scene}手持{product.name}靠近镜头，产品特写开场",
            hook,
        ),
        (
            "痛点演示",
            f"展示使用前的真实状态，人物皱眉摇头，突出麻烦之处",
            f"以前每次都要费半天劲，{product.audience}都懂这种麻烦。",
        ),
    ]
    for i, point in enumerate(points):
        roles.append(
            (
                f"卖点演示{i + 1}",
                f"人物实际使用{product.name}，清楚展示「{point}」的过程和结果",
                f"{point}，效果你自己看。",
            )
        )
    roles.append(
        (
            "效果对比",
            "使用前后同机位对比，人物满意点头，产品再次靠近镜头",
            "前后一对比，差别太明显了。",
        )
    )
    roles.append(
        (
            "行动号召",
            f"人物微笑手持{product.name}对镜头说话，手势指向下方",
            "需要的点下方链接，趁活动赶紧囤。",
        )
    )

    # Trim or keep roles to match the requested duration; always keep hook + CTA.
    if len(roles) > count:
        middle = roles[1:-1][: count - 2]
        roles = [roles[0], *middle, roles[-1]]

    for i, (role, visual, line) in enumerate(roles, start=1):
        prompt = (
            f"{BASE_STYLE}, 场景:{product.scene}, 画面:{visual}, "
            f"人物口型与台词同步:「{line}」"
        )
        segments.append(Segment(i, role, visual, line, prompt))

    checklist = [
        "每段人物是同一个人，脸、发型、服装前后一致",
        "产品形状、颜色、标签与实物一致，没有变形或乱码",
        "使用前后的状态变化真实、清楚，没有跳变",
        "手部动作自然，手指数量正确",
        "配音只有一条人声，情绪自然，字幕与口播对齐",
        "前3秒有产品特写或效果钩子",
        "结尾有明确的行动号召",
    ]
    return ProductionSheet(product=product, hook=hook, segments=segments, checklist=checklist)


def render_markdown(sheet: ProductionSheet) -> str:
    p = sheet.product
    lines = [
        f"# {p.name} 带货视频制作单（{p.seconds}秒）",
        "",
        f"- 场景：{p.scene}",
        f"- 目标人群：{p.audience}",
        f"- 卖点：{'、'.join(p.points)}",
        f"- 开场钩子：{sheet.hook}",
        "",
        "## 分镜与提示词",
        "",
    ]
    for seg in sheet.segments:
        lines += [
            f"### 第{seg.index}段 · {seg.role}（约{SEGMENT_SECONDS}秒）",
            f"- 画面：{seg.visual}",
            f"- 台词：{seg.line}",
            f"- 生成提示词：{seg.prompt}",
            f"- 负面提示词：{NEGATIVE_PROMPT}",
            "",
        ]
    lines += ["## 发布前检查清单", ""]
    lines += [f"- [ ] {item}" for item in sheet.checklist]
    lines.append("")
    return "\n".join(lines)


def sheet_to_dict(sheet: ProductionSheet) -> dict:
    p = sheet.product
    return {
        "product": p.name,
        "points": p.points,
        "scene": p.scene,
        "audience": p.audience,
        "seconds": p.seconds,
        "hook": sheet.hook,
        "segments": [
            {
                "index": s.index,
                "role": s.role,
                "visual": s.visual,
                "line": s.line,
                "prompt": s.prompt,
                "negative_prompt": NEGATIVE_PROMPT,
            }
            for s in sheet.segments
        ],
        "checklist": sheet.checklist,
    }
