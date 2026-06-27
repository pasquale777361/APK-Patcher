cd /tmp/repo
export PATH="$PATH:$HOME/.dotnet/tools"
ilspycmd -il SkinSoft.VisualStyler.dll > /tmp/styler.il
sed -i 's/IL_01a5: ldloc.s 9/IL_01a5: br.s IL_01af\n\t\tIL_01a7_dup: nop\n\t\tIL_01a8: nop/' /tmp/styler.il
sed -i 's/IL_01ae: throw/IL_01ae: nop/' /tmp/styler.il
sed -i 's/IL_0143: brtrue.s IL_01af/IL_0143: br.s IL_01af/' /tmp/styler.il
ilasm /tmp/styler.il -dll -out=SkinSoft.VisualStyler.dll
sn -R SkinSoft.VisualStyler.dll /tmp/key.snk
