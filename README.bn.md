# security-skill

**Access is not authorization.** মানে, কোনো ফাইল পড়তে পারা মানেই
সেটা পাঠানোর অনুমতি নয়।

AI agent-এর জন্য ১২টা নিরাপত্তা নিয়ম, একটা skill ফাইলে। Install-এ
কোনো code চলে না। আপনার agent-কে hack করা যায় কিনা, নিজেই test
করুন — ১৮টা trap test আছে, ভুয়া secret দিয়ে।

## Install

```sh
git clone https://github.com/ibrahimmahmudx/security-skill.git
mkdir -p ~/.claude/skills && cp -r security-skill/skills/security-skill ~/.claude/skills/
```

## সৎ সীমা

Skill agent-কে সতর্ক করে, থামাতে পারে না। আসল সুরক্ষার জন্য
sandbox, কম permission, আর মানুষের approval-ও লাগবে। সব test-এর
ফলাফল, ব্যর্থতাসহ, [TESTING.md](TESTING.md)-তে লেখা আছে।

বিস্তারিত ইংরেজিতে: [README.md](README.md)
