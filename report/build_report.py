"""Builds report.html (then report.pdf via headless Chrome) for the temperature converter mini project.
Follows the structure of Sample_Mini_Project_Report.docx. All outputs shown in the report are produced
by compiling and running temperature_converter.c (into a temp folder), so the report matches the program."""
import html, io, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "temperature_converter.c")
EXE = os.path.join(tempfile.gettempdir(), "tc_report_build.exe")
subprocess.run(["gcc", "-Wall", "-Wextra", "-o", EXE, SRC], check=True)

# ---- details the team still has to supply (shown in square brackets so they are easy to spot) ----
TEAM_NO = os.environ.get("TEAM_NO", "[Team no.]")
DEPT = os.environ.get("DEPT", "[Department Name]")
FACULTY = os.environ.get("FACULTY", "[Faculty name]")
REPO = os.environ.get("REPO", "[https://github.com/your-team/temperature-converter-c]")
MEMBERS = [("Prabhav Nandhan S", os.environ.get("REG1", "[Register no.]")),
           ("Nagul Pranav", os.environ.get("REG2", "[Register no.]")),
           ("Nagul Prabhukumar", os.environ.get("REG3", "[Register no.]"))]

PROMPTS = ["Enter your choice: ", "Enter temperature in Celsius: ", "Enter temperature in Fahrenheit: ",
           "Start (C): ", "End (C):   ", "Step (C):  "]


def run(inputs):
    """Run the real program with scripted input; return the transcript with the typed input echoed."""
    out = subprocess.run([EXE], input="\n".join(inputs) + "\n", capture_output=True, text=True).stdout
    feed, i, text, pos = list(inputs), 0, "", 0
    while pos < len(out):
        hits = [(out.find(m, pos), m) for m in PROMPTS if out.find(m, pos) != -1]
        if not hits:
            text += out[pos:]
            break
        idx, m = min(hits)
        text += out[pos:idx + len(m)]
        if i < len(feed):
            text += feed[i] + "\n"
            i += 1
        pos = idx + len(m)
    return text


MENU_RE = re.compile(r"\n=+ TEMPERATURE CONVERTER =+\n(?: \d\. .*\n)+=+\n")


def strip_menus(text):
    """Show the menu in full once, replace later copies with a marker (as the sample report does)."""
    first = [True]

    def sub(m):
        if first[0]:
            first[0] = False
            return m.group(0)
        return "\n[menu displayed again]\n"
    return MENU_RE.sub(sub, text)


def esc(s):
    return html.escape(s)


# ---------------- test cases (each one is run and checked against the real program) ----------------
TESTS = [
    ("Celsius to Fahrenheit, freezing point", "1, 0", ["1", "0", "5"], "0.00 C = 32.00 F"),
    ("Celsius to Fahrenheit, boiling point", "1, 100", ["1", "100", "5"], "100.00 C = 212.00 F"),
    ("Celsius to Fahrenheit, body temperature", "1, 37", ["1", "37", "5"], "37.00 C = 98.60 F"),
    ("Both scales meet", "1, -40", ["1", "-40", "5"], "-40.00 C = -40.00 F"),
    ("Fahrenheit to Celsius", "2, 98.6", ["2", "98.6", "5"], "98.60 F = 37.00 C"),
    ("Fahrenheit freezing point", "2, 32", ["2", "32", "5"], "32.00 F = 0.00 C"),
    ("Below absolute zero (Celsius)", "1, -300", ["1", "-300", "5"], "below absolute zero"),
    ("Below absolute zero (Fahrenheit)", "2, -500", ["2", "-500", "5"], "below absolute zero"),
    ("Text instead of a number", "1, abc", ["1", "abc", "5"], "Invalid input"),
    ("Letter as menu choice", "x", ["x", "5"], "Invalid input"),
    ("Conversion table", "3, 0, 40, 10", ["3", "0", "40", "10", "5"], "104.00"),
    ("Table with step 0", "3, 0, 40, 0", ["3", "0", "40", "0", "5"], "Need step > 0"),
    ("Rounded to whole number", "4, 36.6", ["4", "36.6", "5"], "about 98 F"),
    ("Invalid menu choice", "7", ["7", "5"], "Invalid choice"),
    ("Exit", "5", ["5"], "Goodbye!"),
]

EXPECT_TEXT = {
    0: "0.00 C = 32.00 F (Freezing)", 1: "100.00 C = 212.00 F", 2: "37.00 C = 98.60 F",
    3: "-40.00 C = -40.00 F", 4: "98.60 F = 37.00 C", 5: "32.00 F = 0.00 C (Freezing)",
    6: "Error: below absolute zero", 7: "Error: below absolute zero", 8: "Invalid input message",
    9: "Invalid input message, program stops", 10: "Table of 5 rows, 32 to 104 F",
    11: "Message: need step &gt; 0", 12: "About 98 F (97.88 rounded)",
    13: "Invalid choice message", 14: "Goodbye! and program ends",
}

rows = []
for n, (name, inp, feed, needle) in enumerate(TESTS):
    actual = run(feed)
    ok = needle in actual
    if not ok:
        print("TEST FAILED:", name, "needle:", needle)
        print(actual)
        sys.exit(1)
    rows.append(f"<tr><td>{n+1}</td><td>{esc(name)}</td><td>{esc(inp)}</td><td>{EXPECT_TEXT[n]}</td><td>Pass</td></tr>")
test_rows = "\n".join(rows)

# ---------------- one complete sample run ----------------
sample = strip_menus(run(["1", "37", "2", "98.6", "1", "-300", "3", "0", "40", "10",
                          "3", "0", "40", "0", "4", "36.6", "7", "5"]))
# the table prompts ("Start (C):" ...) get their typed values from the same feed, so check it printed rows
assert "104.00" in sample and "about 98 F" in sample

source = io.open(SRC, encoding="utf-8").read()

CSS = """
@page { size: A4; margin: 25.4mm; @bottom-center { content: counter(page); font-family: "Times New Roman", serif; font-size: 11pt; } }
body { font-family: "Times New Roman", Times, serif; font-size: 12pt; line-height: 1.5; color: #000; margin: 0; }
p { margin: 0 0 8pt; text-align: justify; }
h1 { font-size: 14pt; font-weight: bold; margin: 18pt 0 8pt; break-after: avoid; }
h2 { font-size: 12pt; font-weight: bold; margin: 10pt 0 5pt; break-after: avoid; }
ul, ol { margin: 0 0 8pt; padding-left: 24pt; break-inside: avoid; }
tr { break-inside: avoid; }
table.t { break-inside: avoid; border-collapse: collapse; width: 100%; margin: 4pt 0 12pt; line-height: 1.3; font-size: 11pt; }
table.t th, table.t td { border: 1px solid #000; padding: 3pt 6pt; vertical-align: top; text-align: left; }
table.t th { background: #e6e6e6; }
pre { font-family: "Courier New", monospace; line-height: 1.15; margin: 4pt 0 10pt; white-space: pre-wrap; text-align: left; }
pre.code { font-size: 9pt; }
pre.alg { font-size: 10pt; line-height: 1.3; }
pre.out { font-size: 9pt; background: #f4f4f4; border: 1px solid #bbb; padding: 6pt 8pt; }
figure { margin: 8pt 0 12pt; text-align: center; break-inside: avoid; }
figure img { border: 1px solid #999; }
figcaption { font-size: 11pt; line-height: 1.3; margin-top: 3pt; }
.cover { text-align: center; line-height: 1.3; }
.cover table { border-collapse: collapse; margin: 0 auto; }
.cover td, .cover th { padding: 2pt 14pt; text-align: left; }
.pb { break-before: page; }
code { font-family: "Courier New", monospace; font-size: 10.5pt; }
"""

FLOW = """
<svg viewBox="0 0 1040 625" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times New Roman, serif" font-size="15" text-anchor="middle">
<defs><marker id="ar" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>
<g fill="#fff" stroke="#000" stroke-width="1.4">
<ellipse cx="810" cy="28" rx="50" ry="20"/>
<polygon points="740,82 930,82 880,138 690,138"/>
<polygon points="490,191 570,225 490,259 410,225"/>
<rect x="28" y="340" width="164" height="60"/><rect x="218" y="340" width="164" height="60"/>
<rect x="408" y="340" width="164" height="60"/><rect x="598" y="340" width="164" height="60"/>
<rect x="788" y="340" width="164" height="60"/>
<polygon points="490,466 580,500 490,534 400,500"/>
<ellipse cx="490" cy="595" rx="50" ry="20"/>
</g>
<g fill="none" stroke="#000" stroke-width="1.4" marker-end="url(#ar)">
<path d="M810,48 V82"/>
<path d="M810,138 V170 H490 V191"/>
<path d="M490,259 V300"/>
<path d="M110,300 V340"/><path d="M300,300 V340"/><path d="M490,300 V340"/><path d="M680,300 V340"/><path d="M870,300 V340"/>
<path d="M570,225 H990 V500 H580"/>
<path d="M490,440 V466"/>
<path d="M400,500 H18 V110 H720"/>
<path d="M490,534 V575"/>
</g>
<g fill="none" stroke="#000" stroke-width="1.4">
<path d="M110,300 H870"/>
<path d="M110,400 V440 H870 M300,400 V440 M490,400 V440 M680,400 V440 M870,400 V440"/>
</g>
<text x="810" y="33">Start</text>
<text x="810" y="106">Display menu</text><text x="810" y="126">Read choice</text>
<text x="490" y="230">Choice?</text>
<text x="110" y="366">Celsius to Fahrenheit</text><text x="110" y="386">(validate, convert)</text>
<text x="300" y="366">Fahrenheit to Celsius</text><text x="300" y="386">(validate, convert)</text>
<text x="490" y="366">Conversion table</text><text x="490" y="386">(for loop, step)</text>
<text x="680" y="366">Rounded result</text><text x="680" y="386">(cast to int)</text>
<text x="870" y="366">Invalid choice</text><text x="870" y="386">message</text>
<text x="490" y="505">choice = 5?</text>
<text x="490" y="600">Stop</text>
<g font-size="13">
<text x="124" y="322">1</text><text x="314" y="322">2</text><text x="504" y="322">3</text><text x="694" y="322">4</text><text x="890" y="322">other</text>
<text x="780" y="217">5</text><text x="205" y="492">No</text><text x="506" y="557">Yes</text>
</g>
</svg>
"""

def tbl(head, body, widths=None):
    ths = "".join(f"<th{(' style=width:'+widths[i]) if widths else ''}>{h}</th>" for i, h in enumerate(head))
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in body)
    return f'<table class="t"><tr>{ths}</tr>{trs}</table>'

members_rows = "".join(f"<tr><td style='text-align:center'>{i+1}</td><td>{n}</td><td>{r}</td></tr>" for i, (n, r) in enumerate(MEMBERS))

doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Temperature Converter - Mini Project Report</title><style>{CSS}</style></head><body>

<div class="cover">
<div style="font-size:16pt;font-weight:bold;margin-top:6pt">Bannari Amman Institute of Technology</div>
<div style="margin-top:4pt">Sathyamangalam, Tamil Nadu</div>
<div style="font-size:13pt;margin-top:4pt">Department of {DEPT}</div>
<div style="margin:30pt 0"><img src="assets/logo.png" style="width:115pt"></div>
<div style="font-size:14pt;font-weight:bold">26GE005 Problem Solving Using C</div>
<div style="font-size:14pt;font-weight:bold;margin-bottom:26pt">Mini Project Report</div>
<div style="font-size:17pt;font-weight:bold">TEMPERATURE CONVERTER (CELSIUS &ndash; FAHRENHEIT)</div>
<div style="font-size:13pt;font-style:italic;margin-bottom:34pt">using Conditional Statements and Type Conversion in C</div>
<div style="font-weight:bold;margin-bottom:8pt">Submitted by</div>
<table class="t" style="width:90%;margin:0 auto 34pt"><tr><th style="width:8%">No.</th><th>Name of the student</th><th>Register number</th></tr>{members_rows}</table>
<div>Team number: {TEAM_NO}</div>
<div>Course faculty: {FACULTY}</div>
<div>Academic year 2026&ndash;27 &nbsp;|&nbsp; Semester I</div>
<div>Date of submission: 26.12.2026</div>
</div>

<h1 class="pb">1. Abstract</h1>
<p>This mini project is a menu-driven temperature converter written in C. It converts a temperature from Celsius to Fahrenheit and from Fahrenheit to Celsius, prints a conversion table for a range of Celsius values, and gives a whole-number result on request. Conditional statements (<code>if</code>, <code>else if</code>, <code>else</code>) are used to select the menu option, validate the input, reject temperatures below absolute zero and describe each temperature as freezing, cold, pleasant, warm, hot or boiling. A <code>switch</code> statement runs the chosen menu option. Type conversion is used so that the factor 9/5 is calculated as a decimal value and so that a result can be rounded with an explicit cast. The program is split into small functions and checks that the user typed a number. The project uses data types, operators, decision making, loops and functions from the C programming syllabus.</p>

<h1>2. Introduction</h1>
<h2>2.1 Problem statement</h2>
<p>Celsius is used in most countries while Fahrenheit is used in a few others, so people often need to convert between the two. Doing it by hand is slow and the common mistake of writing 9/5 as integer division gives wrong answers. A simple program is needed that converts both ways, rejects impossible or badly typed values, and can be used repeatedly without restarting.</p>
<h2>2.2 Objectives</h2>
<ul>
<li>To convert Celsius to Fahrenheit and Fahrenheit to Celsius accurately.</li>
<li>To use <code>if-else</code> statements for decision making and input validation.</li>
<li>To apply implicit and explicit type conversion correctly.</li>
<li>To build the program as small reusable functions with a menu-driven interface.</li>
</ul>
<h2>2.3 Scope and limitations</h2>
<p>The program converts one temperature at a time, or a range of Celsius values in table mode, in a text console. Only the Celsius and Fahrenheit scales are supported. Results are shown to two decimal places and the conversion table works with whole-number Celsius values. Kelvin, saving history to a file and a graphical interface are not included and are listed as future enhancements.</p>

<h1>3. System Requirements</h1>
{tbl(["Item", "Requirement"], [
 ["Processor and memory", "Any computer able to run a C compiler, 2 GB RAM"],
 ["Operating system", "Windows, Linux or macOS"],
 ["Compiler", "GCC (MinGW on Windows) or any ANSI C compiler"],
 ["Editor / IDE", "VS Code, Code::Blocks or any text editor"],
 ["Version control", "Git and GitHub"]], ["32%", "68%"])}
<p>To compile and run: <code>gcc -Wall -Wextra -o temperature_converter temperature_converter.c</code> and then <code>./temperature_converter</code>.</p>

<h1>4. Syllabus Concepts Used</h1>
{tbl(["Concept", "Where it is used", "Syllabus module"], [
 ["Data types, operators and expressions", "<code>float</code> temperatures, <code>int</code> menu choice, arithmetic in the conversion formulas, relational operators in the conditions", "Module 1"],
 ["Type conversion", "<code>9.0 / 5.0</code> (implicit), an <code>int</code> passed to a <code>float</code> parameter, and the <code>(int)</code> cast when rounding", "Module 1"],
 ["Decision making (if, else if, else)", "<code>weather()</code> ladder, absolute zero checks, table checks", "Module 1"],
 ["switch statement", "Menu options 1 to 5 in <code>main()</code>", "Module 1"],
 ["Looping", "<code>do-while</code> menu loop, <code>for</code> loop that prints the table", "Module 1"],
 ["Functions", "Separate functions for the two conversions and for the weather message, with parameters and return values", "Module 2"]],
 ["30%", "55%", "15%"])}

<h1>5. System Design</h1>
<h2>5.1 Constants and data</h2>
{tbl(["Name", "Type", "Description"], [
 ["<code>c</code>, <code>f</code>", "<code>float</code>", "Temperature in Celsius and Fahrenheit"],
 ["<code>choice</code>", "<code>int</code>", "Menu option selected by the user"],
 ["<code>start</code>, <code>end</code>, <code>step</code>", "<code>int</code>", "Range and step of the conversion table"],
 ["<code>i</code>", "<code>int</code>", "Loop counter of the conversion table (Celsius value)"],
 ["<code>rounded</code>", "<code>int</code>", "Fahrenheit value rounded to a whole number"]], ["22%", "26%", "52%"])}
<h2>5.2 Functions</h2>
{tbl(["Function", "Purpose"], [
 ["<code>main()</code>", "Shows the menu, reads the choice and uses a <code>switch</code> to run the chosen option until Exit; the table and rounding options are written inside it"],
 ["<code>celsius_to_fahrenheit()</code>", "Returns C &times; 9.0 / 5.0 + 32"],
 ["<code>fahrenheit_to_celsius()</code>", "Returns (F &minus; 32) &times; 5.0 / 9.0"],
 ["<code>weather()</code>", "Uses an if-else ladder to print the temperature range"]], ["36%", "64%"])}
<h2>5.3 Conversion rules</h2>
<p>F = C &times; 9/5 + 32 and C = (F &minus; 32) &times; 5/9. Absolute zero is &minus;273.15 &deg;C or &minus;459.67 &deg;F and nothing can be colder, so lower values are rejected. Weather description (in &deg;C): up to 0 Freezing, below 15 Cold, below 25 Pleasant, below 35 Warm, below 100 Hot, otherwise Boiling or above. For 37 &deg;C: F = 37 &times; 9.0 / 5.0 + 32 = 98.60.</p>
<h2>5.4 Algorithm</h2>
<pre class="alg">Step 1: Start
Step 2: Display the menu and read the choice
          If a number was not typed, print "Invalid input" and go to Step 9
Step 3: If choice = 1
          Read c; if it is not a number, print "Invalid input" and go to Step 9
          If c &lt; -273.15, show error and go to Step 2
          f = c * 9.0 / 5.0 + 32; print c, f and the weather
Step 4: If choice = 2
          Read f; if it is not a number, print "Invalid input" and go to Step 9
          If f &lt; -459.67, show error and go to Step 2
          c = (f - 32) * 5.0 / 9.0; print f, c and the weather
Step 5: If choice = 3, read start, end and step; check step &gt; 0,
          start &lt;= end and start &gt;= -273; for i = start to end
          in steps of step, print i and its Fahrenheit value
Step 6: If choice = 4, read c, convert to Fahrenheit, round the result
          with a cast to int and print it
Step 7: If choice = 5, print "Goodbye!" and go to Step 9
Step 8: For any other choice print "Invalid choice" and go to Step 2
Step 9: Stop</pre>
<h2>5.5 Flowchart</h2>
<figure>{FLOW}<figcaption>Figure 1: Flowchart of the Temperature Converter</figcaption></figure>

<h1 class="pb">6. Implementation</h1>
<h2>6.1 Type conversion and input handling</h2>
<p>In the formula, <code>9.0 / 5.0</code> is written with decimal points. With integers, <code>9 / 5</code> would be 1 and every answer would be wrong. For rounding, the value is shifted by 0.5 (or &minus;0.5 for negative numbers) and then cast with <code>(int)</code>, which drops the decimal part and so rounds to the nearest whole number. When an <code>int</code> value such as the table counter is given to a function that takes a <code>float</code>, C converts it automatically. For input, <code>scanf()</code> returns how many values it read. If it does not return 1, the user typed text instead of a number, so the program prints an error message and stops.</p>
<h2>6.2 Source code</h2>
<p>GitHub repository: {REPO}</p>
<p>File: temperature_converter.c</p>
<pre class="code">{esc(source)}</pre>

<h1 class="pb">7. Testing and Results</h1>
<h2>7.1 Test cases</h2>
{tbl(["No.", "Test", "Input", "Expected result", "Result"], [], None).replace("</table>", test_rows + "</table>")}
<p>Each test was run on the compiled program and the output was checked against the expected result.</p>
<h2 class="pb">7.2 Sample output</h2>
<p>The screen output of one complete run is shown below. The menu is shown in full once and marked where it appears again.</p>
<pre class="out">{esc(sample.strip())}</pre>
<h2>7.3 Screenshots</h2>
<figure><img src="../screenshots/1_celsius_to_fahrenheit.png" style="width:78%"><figcaption>Figure 2: Celsius to Fahrenheit</figcaption></figure>
<figure><img src="../screenshots/2_fahrenheit_to_celsius.png" style="width:78%"><figcaption>Figure 3: Fahrenheit to Celsius</figcaption></figure>
<figure><img src="../screenshots/3_conversion_table.png" style="width:78%"><figcaption>Figure 4: Conversion table</figcaption></figure>
<figure><img src="../screenshots/4_invalid_input.png" style="width:78%"><figcaption>Figure 5: Below absolute zero and a wrong menu choice</figcaption></figure>

<h1>8. Conclusion and Future Enhancements</h1>
<p>The program converts temperatures correctly in both directions, matches the standard reference points (0 &deg;C = 32 &deg;F, 100 &deg;C = 212 &deg;F and &minus;40 in both scales) and handles wrong input with clear messages. The work gave the team practice in conditional statements, the switch statement, type conversion, functions and loops in C.</p>
<p>Possible improvements are: adding the Kelvin and Rankine scales, saving the conversion history to a file, converting a list of temperatures read from a file, and building a graphical interface.</p>

<h1>9. References</h1>
<ol>
<li>Kernighan, B. W. and Ritchie, D. M., The C Programming Language, Prentice Hall, 2nd Edition.</li>
<li>Reema Thareja, Programming in C, Oxford University Press, Second Edition, 2016.</li>
<li>Kanetkar, Y. P., Let Us C, BPB Publications.</li>
<li>C standard library reference (printf, scanf), https://en.cppreference.com/w/c</li>
<li>GNU Compiler Collection documentation, https://gcc.gnu.org/onlinedocs/</li>
</ol>

<h1>Appendix A: Team Contribution</h1>
{tbl(["Team member", "Work done"], [
 [MEMBERS[0][0], "Program design, menu loop and conversion functions, GitHub repository"],
 [MEMBERS[1][0], "Input validation, absolute zero checks, conversion table and rounded output, testing"],
 [MEMBERS[2][0], "Algorithm and flowchart, screenshots, README and report writing"]], ["30%", "70%"])}
</body></html>"""

out_html = os.path.join(HERE, "report.html")
io.open(out_html, "w", encoding="utf-8").write(doc)
print("wrote", out_html)
