export PATH="$PATH:$HOME/.dotnet/tools"
cd /tmp/repo
git checkout -- SkinSoft.VisualStyler.dll
sn -k /tmp/key2.snk
sn -p /tmp/key2.snk /tmp/pub2.snk
sn -t /tmp/pub2.snk > /tmp/pub_token.txt
TOKEN=$(grep "Public Key Token" /tmp/pub_token.txt | awk '{print $4}')
echo "New Token: $TOKEN"
