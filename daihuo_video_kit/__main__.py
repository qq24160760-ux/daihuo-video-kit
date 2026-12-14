"""Command line entry point: python3 -m daihuo_video_kit --product ... """

from __future__ import annotations

import argparse
import json
import sys

from .core import Product, build_sheet, render_markdown, sheet_to_dict


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="daihuo-video-kit",
        description="生成 AI 带货短视频的口播脚本、分镜和提示词制作单",
    )
    parser.add_argument("--product", required=True, help="产品名，如：厨房油污净")
    parser.add_argument(
        "--points",
        required=True,
        help="卖点，逗号分隔，如：一喷一擦,免拆洗,不伤手",
    )
    parser.add_argument("--scene", default="明亮的室内", help="拍摄场景")
    parser.add_argument("--audience", default="普通消费者", help="目标人群")
    parser.add_argument(
        "--seconds", type=int, default=30, choices=[15, 30, 45, 60], help="视频时长（秒）"
    )
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--output", help="输出文件路径，不填则打印到终端")
    args = parser.parse_args(argv)

    points = [p.strip() for p in args.points.replace("，", ",").split(",") if p.strip()]
    product = Product(
        name=args.product,
        points=points,
        scene=args.scene,
        audience=args.audience,
        seconds=args.seconds,
    )
    sheet = build_sheet(product)
    text = (
        json.dumps(sheet_to_dict(sheet), ensure_ascii=False, indent=2)
        if args.format == "json"
        else render_markdown(sheet)
    )
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        print(f"已写入 {args.output}", file=sys.stderr)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
