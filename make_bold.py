import configparser

import fontforge

settings = configparser.ConfigParser()
settings.read("build.ini", encoding="utf-8")
SOURCE_FONTS_DIR = settings.get("DEFAULT", "SOURCE_FONTS_DIR")


def main():
    font = fontforge.open(f"{SOURCE_FONTS_DIR}/0xProto/0xProto-Italic.ttf")

    print("***** BoldItalic用の太字フォントを作成します *****")

    for i, glyph in enumerate(font.glyphs()):
        if i % 100 == 0:
            print(f"{i}文字目を処理中")
        if glyph.isWorthOutputting():
            glyph.stroke(
                "circular",
                36,
                "nib",
                "miter",
                removeinternal=True,
                removeoverlap="none",
            )
            glyph.removeOverlap()
            glyph.round()
            # removeOverlap で生じる退化輪郭 (幅または高さが 0 の輪郭) を除去する
            if len(glyph.foreground) > 0:
                cleaned_layer = fontforge.layer()
                cleaned_layer.is_quadratic = glyph.foreground.is_quadratic
                removed = False
                for contour in glyph.foreground:
                    bb = contour.boundingBox()
                    if (bb[2] - bb[0]) > 0 and (bb[3] - bb[1]) > 0:
                        cleaned_layer += contour
                    else:
                        removed = True
                if removed:
                    glyph.foreground = cleaned_layer
                    glyph.correctDirection()

    # ttfファイルを保存
    font.generate(f"{SOURCE_FONTS_DIR}/custom-0xProto-BoldItalic.ttf")


if __name__ == "__main__":
    main()
