#!/usr/bin/env python3
"""Builds notes/*.html from notes/src/*.body.html. Run: python3 build.py"""
import re, pathlib
here = pathlib.Path(__file__).parent
PAGES = [  # (file, nav title, h1, lead)
 ("basics", "Java Basics", "Java Basics", "JVM/JDK/JRE, platform independence, security, pass-by-value, type casting, access levels and other fundamentals the exams ask but the syllabus never names."),
 ("unit1", "Unit 1 · OOP Foundations", "Unit 1 — Object-Oriented Foundations", "OOP paradigm, encapsulation, modularity, identifying classes, constructors, class relationships, interfaces and inheritance."),
 ("unit2", "Unit 2 · Inheritance & Objects", "Unit 2 — Inheritance, Abstraction and Comparing Objects", "Polymorphism using inheritance, method resolution, interfaces vs inheritance, constructor invocation, abstract and immutable classes, the Object class, equals/hashCode, Comparable and Comparator."),
 ("unit3", "Unit 3 · Cloning, Exceptions, I/O, UML", "Unit 3 — Cloning, Generics, Exceptions, I/O, Serialization and UML", "Object cloning, generic programming, defensive and secure programming, exception handling, I/O streams, serialization and UML (sequence, class, use case)."),
 ("unit4", "Unit 4 · Multithreading", "Unit 4 — Multithreading, Parallel Performance and Thread Pools", "Threads and their life cycle, Runnable and Thread, Amdahl's law, speedup, parallel efficiency, the multithreaded client-server application and thread pools (ExecutorService, ForkJoinPool)."),
 ("unit5", "Unit 5 · Design Patterns and Mutual Exclusion", "Unit 5 — Design Patterns and Mutual Exclusion", "Design patterns (Singleton, Factory Method, Adapter, Façade, Observer, State) with UML class diagrams and programs, plus race conditions, mutual exclusion, monitor locks and deadlocks."),
]
ORDER = {
 "unit4": ["q-phases","q-ways","q-sync","q-amdahl-24","q-amdahl-25","q-amdahl-26","q-pool-steps","q-pool-prog"],
 "unit5": ["q-pattern-role","q-four-patterns","q-race","q-deadlock"],
 "unit3": ["q-clone","q-exc-file","q-exc-aioobe","q-exc-basic","q-exc-multi","q-streams","q-defensive","q-generics","q-serial","q-uml-diff","q-hospital"],
 "basics": ["q-platform","q-jdk","q-main","q-pass","q-cast","q-security","q-nonew","q-this","q-inh-types","q-poly-types","q-access","q-package"],
 "unit2": ["q-poly-both","q-method-res","q-iface-vs-inh","q-ctor-order","q-abstract","q-immutable","q-object","q-eq","q-comparable","q-cmp"],
 "unit1": ["q-pillars","q-encap","q-modular","q-reuse","q-identify","q-lms","q-ctor","q-instance","q-methods","q-relations","q-interface-def","q-iface-sig","q-multi","q-ifaceabs","q-vehicle","q-poly-imp","q-overload","q-hier"],
}
POINTERS = {  # heading text -> answer ids shown as links under the tags line
 "unit4": {
  "1. Introduction to multithreading": ["q-ways"],
  "2. Thread life cycle and thread methods": ["q-phases","q-pool-prog"],
  "3. Creating threads: <code>Thread</code> class and <code>Runnable</code> interface": ["q-ways","q-phases"],
  "4. Synchronization and inter-thread communication (introduction)": ["q-sync"],
  "5. Amdahl's law": ["q-amdahl-24","q-amdahl-25","q-amdahl-26"],
  "6. Speedup": ["q-amdahl-24","q-amdahl-26"],
  "7. Parallel efficiency": ["q-amdahl-24","q-amdahl-26"],
  "9. Thread pools: <code>ExecutorService</code> and <code>ForkJoinPool</code>": ["q-pool-steps","q-pool-prog"],
 },
 "unit5": {
  "1. Introduction to design patterns": ["q-pattern-role"],
  "2. Singleton pattern (creational)": ["q-four-patterns"],
  "3. Factory Method pattern (creational)": ["q-four-patterns"],
  "4. Adapter pattern (structural)": ["q-four-patterns"],
  "5. Façade pattern (structural)": ["q-four-patterns"],
  "9. Race conditions": ["q-race"],
  "10. Mutual exclusion and monitor locks": ["q-race"],
  "11. Deadlocks": ["q-deadlock"],
 },
 "unit3": {
  "1. Object cloning": ["q-clone"],
  "2. Generic programming": ["q-generics"],
  "3. Defensive and secure programming": ["q-defensive"],
  "4. Exception handling": ["q-exc-basic","q-exc-aioobe","q-exc-multi","q-exc-file"],
  "5. I/O streams": ["q-streams"],
  "6. Object serialization and deserialization": ["q-serial"],
  "7. Unified Modeling Language (UML)": ["q-uml-diff","q-hospital"],
 },
 "unit2": {
  "1. Polymorphism using inheritance": ["q-poly-both"],
  "2. Method resolution in Java": ["q-method-res","q-poly-both"],
  "3. Interfaces vs inheritance": ["q-iface-vs-inh"],
  "4. Constructor invocation in an inheritance tree": ["q-ctor-order"],
  "5. Abstract classes": ["q-abstract"],
  "6. Immutable classes": ["q-immutable"],
  "7. The <code>Object</code> class": ["q-object"],
  "8. Comparing objects": ["q-eq","q-comparable","q-cmp"],
 },
 "basics": {
  "1. How a Java program runs": ["q-platform","q-jdk"],
  "2. JDK vs JRE vs JVM": ["q-jdk"],
  "3. The <code>main()</code> method": ["q-main"],
  "4. Pass by value vs pass by reference": ["q-pass"],
  "5. Type casting": ["q-cast"],
  "6. Java security": ["q-security"],
  "7. Creating an object without <code>new</code>": ["q-nonew"],
  "8. The <code>this</code> keyword": ["q-this"],
  "9. Access modifiers (levels of access protection)": ["q-access"],
  "10. Packages": ["q-package"],
  "12. Inheritance types and polymorphism (asked in Sep 2025 mid-sem)": ["q-inh-types","q-poly-types"],
 },
 "unit1": {
  "1. Introduction to the Object-Oriented Paradigm": ["q-pillars"],
  "2. Data encapsulation": ["q-encap","q-pillars"],
  "3. Modularity": ["q-modular","q-encap"],
  "4. Code reuse": ["q-reuse","q-encap"],
  "5. Identifying classes and objects": ["q-identify","q-lms"],
  "6. Working with objects": ["q-ctor","q-instance"],
  "6.5 Methods": ["q-methods"],
  "7. Class relationships": ["q-relations","q-lms"],
  "8. Interfaces": ["q-interface-def","q-iface-sig","q-multi","q-ifaceabs"],
  "9. Polymorphism using interfaces": ["q-vehicle","q-poly-imp","q-overload"],
  "10. Inheritance": ["q-hier","q-reuse"],
 },
}
def load_answers(f, body):
    blocks = {}
    for name in (f"{f}.answers.html", f"{f}.answers_new.html", f"{f}.answers2.html"):
        p = here / "src" / name
        if p.exists():
            for b in re.split(r'(?=<div class="qa" id=)', p.read_text()):
                m = re.match(r'<div class="qa" id="([^"]+)"', b)
                if m: blocks[m.group(1)] = b.strip()
    fig = re.search(r'<figure>(?:(?!</figure>).)*Library class diagram(?:(?!</figure>).)*</figure>', body, re.S)
    out = []
    for i in ORDER.get(f, list(blocks)):
        if i in blocks: out.append(blocks[i].replace("%%LIBFIG%%", fig.group(0) if fig else ""))
    missing = [i for i in blocks if i not in ORDER.get(f, blocks)]
    if missing: print("  not in ORDER:", missing)
    return blocks, out
def add_pointers(f, body, blocks):
    titles = {i: re.search(r"<h3>(.*?)</h3>", b).group(1) for i, b in blocks.items()}
    for head, ids in POINTERS.get(f, {}).items():
        links = " · ".join(f'<a href="#{i}">{titles[i]}</a>' for i in ids if i in titles)
        pat = re.compile(r"(<h[23]>" + re.escape(head) + r"</h[23]>\s*<span class=\"tags\">.*?</span></span>)", re.S)
        body, n = pat.subn(lambda m: m.group(1) + f'<p class="goto">📝 <b>Exam answers:</b> {links}</p>', body, count=1)
        if not n: print("  pointer anchor not found:", head)
    return body
def slug(s): return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", s).lower()).strip("-")
for f, nav, h1, lead in PAGES:
    body = (here / "src" / f"{f}.body.html").read_text()
    blocks, ans = load_answers(f, body)
    if ans:
        body = add_pointers(f, body, blocks)
        body += '<h2>PYQ model answers</h2><p>Every past question for this page, written out in full with its model answer. Topics above link here.</p>' + "\n".join(ans)
    toc = []
    def sub(m):
        lvl, txt = m.group(1), m.group(2)
        i = slug(txt); toc.append((lvl, i, re.sub(r"<[^>]+>", "", txt)))
        return f'<h{lvl} id="{i}">{txt}</h{lvl}>'
    body = re.sub(r"<h([23])>(.*?)</h\1>", sub, body)
    side = ['<div class="brand">Advance Programming</div><div class="sub">Java · Theory exam notes</div><h4>Pages</h4>']
    for g, n, *_ in PAGES:
        if g == f:
            side.append(f'<a class="cur" href="{g}.html">{n}</a>')
            side += [f'<a class="t3" data-h="{i}" href="#{i}">{t}</a>' if l == "3" else f'<a data-h="{i}" href="#{i}">{t}</a>' for l, i, t in toc]
        else:
            side.append(f'<a href="{g}.html">{n}</a>')
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{nav} — Advance Programming</title><link rel="stylesheet" href="assets/style.css"><script src="assets/app.js"></script></head>
<body><div class="layout"><aside>{"".join(side)}<button class="toggle" id="tg">Toggle dark / light</button></aside>
<main><h1>{h1}</h1><p class="lead">{lead}</p>{body}</main></div></body></html>'''
    (here / f"{f}.html").write_text(html)
    print("built", f, len(html)//1024, "KB")
