# Keep software shipping.

DevOps and release engineer. Open-source tools that keep software shipping, whether a person or an AI agent wrote the code, even after upstream moves on.

[Blog][blog] · [About][about] · [RSS][rss]

<a href="https://committers.top/lithuania_public"><img src="https://img.shields.io/badge/committers.top-Lithuania_%233-1D6A4B?style=flat&logo=github&logoColor=white&labelColor=24292f" alt="committers.top rank: Lithuania #3, public contributions" height="20"></a>
<a href="https://x.com/xianpengshen"><img src="https://img.shields.io/badge/follow-@xianpengshen-1D6A4B?style=flat&logo=x&logoColor=white&labelColor=24292f" alt="Follow @xianpengshen on X" height="20"></a>
<a href="https://github.com/sponsors/shenxianpeng"><img src="https://img.shields.io/badge/GitHub-Sponsors-1D6A4B?style=flat&logo=githubsponsors&logoColor=white&labelColor=24292f" alt="Sponsor me on GitHub" height="20"></a>
<a href="https://pypi.org/user/xpshen/"><img src="https://img.shields.io/badge/PyPI-packages-1D6A4B?style=flat&logo=pypi&logoColor=white&labelColor=24292f" alt="My PyPI packages" height="20"></a>
<a href="https://shenxianpeng.dev/portfolio/pypistats/"><img src="https://img.shields.io/badge/PyPI-stats-1D6A4B?style=flat&logo=pypi&logoColor=white&labelColor=24292f" alt="My PyPI package stats" height="20"></a>

## Open source

[**cpp-linter**][cpp-linter]: runs clang-format and clang-tidy on every pull request. More than 1,000 repositories depend on it, including projects from:

<p>
  <a href="https://github.com/aws/s2n-tls"><img src="https://github.com/aws.png?size=56" alt="" width="24" align="top"></a> <b>AWS</b>&nbsp;&nbsp;
  <a href="https://github.com/apache/orc"><img src="https://github.com/apache.png?size=56" alt="" width="24" align="top"></a> <b>Apache</b>&nbsp;&nbsp;
  <a href="https://github.com/Samsung/mTower"><img src="https://github.com/Samsung.png?size=56" alt="" width="24" align="top"></a> <b>Samsung</b>&nbsp;&nbsp;
  <a href="https://github.com/qualcomm/eld"><img src="https://github.com/qualcomm.png?size=56" alt="" width="24" align="top"></a> <b>Qualcomm</b>&nbsp;&nbsp;
  <a href="https://github.com/bloomberg/blazingmq"><img src="https://github.com/bloomberg.png?size=56" alt="" width="24" align="top"></a> <b>Bloomberg</b>&nbsp;&nbsp;
  <a href="https://github.com/llnl/AMS"><img src="https://github.com/LLNL.png?size=56" alt="" width="24" align="top"></a> <b>LLNL</b>&nbsp;&nbsp;
  <a href="https://github.com/nextcloud/desktop"><img src="https://github.com/nextcloud.png?size=56" alt="" width="24" align="top"></a> <b>Nextcloud</b>&nbsp;&nbsp;
  <a href="https://github.com/trailofbits/vast"><img src="https://github.com/trailofbits.png?size=56" alt="" width="24" align="top"></a> <b>Trail of Bits</b>&nbsp;&nbsp;
  <a href="https://github.com/libvips/libvips"><img src="https://github.com/libvips.png?size=56" alt="" width="24" align="top"></a> <b>libvips</b>
</p>

[**commit-check**][commit-check]: checks commit messages, branch names and AI attribution, in CI or as a pre-commit hook. More than 80,000 downloads a month.

[**jenkins-lint**][jenkins-lint]: checks Jenkinsfiles without a Jenkins controller. One small binary checks syntax, Declarative Pipeline structure and security, in CI or as a pre-commit hook. Part of the Jenkins project.

[**explain-error**][explain-error-plugin]: explains failed Jenkins builds with AI, and I help maintain the [Simplified Chinese localization plugin][jenkins-zh-cn]. [**Agent8**][agent8] keeps Java 8 build hosts (AIX, Solaris, HP-UX) on a current Jenkins, and [**Extended Security for Jenkins**][jenkins-es] adds later security fixes to 2.541.3, the last LTS that runs on Java 17.

[**clang-tools-static-binaries**][clang-tools]: builds and publishes static clang-format, clang-tidy and other LLVM tools for every LLVM version, so nobody has to build LLVM. Downloaded more than 500,000 times.

[**hadolint-pre-commit**][hadolint-pre-commit]: ships the official hadolint binary on PyPI, so the pre-commit hook installs itself. More than 200,000 downloads a month.

[**MkDocs NG**][mkdocs]: MkDocs 1.x, maintained, so existing sites and their plugins keep building. 1.x is supported until the end of 2028.

Also: [Conventional Branch][conventional-branch] · [gitstats][gitstats] · [Keelhaven][keelhaven] · [release-ledger][release-ledger] · merged PRs in [Python][python-prs] and [PyPA][pypa-prs]

## Writing

<!-- BLOG-POST-LIST:START -->
- [Jenkins Finally Has Its Own zizmor](https://shenxianpeng.dev/posts/2026/jenkins-lint/) - Dec 2, 2026
- [I No Longer Write AGENTS.md for New Projects](https://shenxianpeng.dev/posts/2026/no-more-agents-md/) - Nov 30, 2026
- [30,000 Merges a Day on One Side, Back to Hand-Coding on the Other](https://shenxianpeng.dev/posts/2026/ai-era-qualification/) - Nov 22, 2026<!-- BLOG-POST-LIST:END -->

More [on the blog][blog]. 中文读者请关注公众号「[沈显鹏][qrcode]」。

[about]: https://shenxianpeng.dev/about/
[blog]: https://shenxianpeng.dev/posts/
[rss]: https://shenxianpeng.dev/index.xml
[x]: https://x.com/xianpengshen
[qrcode]: https://github.com/shenxianpeng/blog/blob/main/assets/img/qrcode.jpg
[sponsors]: https://github.com/sponsors/shenxianpeng
[commit-check]: https://github.com/commit-check/commit-check
[conventional-branch]: https://conventionalbranch.org
[cpp-linter]: https://github.com/cpp-linter
[jenkins-lint]: https://github.com/jenkinsci/jenkins-lint
[explain-error-plugin]: https://github.com/jenkinsci/explain-error-plugin
[agent8]: https://github.com/keelinfra/agent8
[jenkins-es]: https://github.com/keelinfra/jenkins-extended-security
[release-ledger]: https://github.com/keelinfra/release-ledger
[clang-tools]: https://github.com/cpp-linter/clang-tools-static-binaries
[gitstats]: https://github.com/shenxianpeng/gitstats
[mkdocs]: https://github.com/mkdocs-ng/mkdocs
[python-prs]: https://github.com/search?q=is%3Apr+author%3Ashenxianpeng+is%3Amerged+user%3Apython&type=pullrequests
[pypa-prs]: https://github.com/search?q=is%3Apr+author%3Ashenxianpeng+is%3Amerged+user%3Apypa&type=pullrequests
[keelhaven]: https://github.com/shenxianpeng/keelhaven
[hadolint-pre-commit]: https://github.com/shenxianpeng/hadolint-pre-commit
[jenkins-zh-cn]: https://github.com/jenkinsci/localization-zh-cn-plugin
