"""Compare lecture notes against a syllabus outline to find missing topics."""
import re
def covered(topic,notes):
    words=[w for w in re.findall(r"[a-z]+",topic.lower()) if len(w)>3]
    hits=sum(1 for w in words if w in notes.lower())
    return hits/max(len(words),1)
def gap_report(syllabus,notes):
    rows=[(t,covered(t,notes)) for t in syllabus]
    return {"covered":[t for t,s in rows if s>=0.99],"partial":[t for t,s in rows if 0<s<0.99],
            "missing":[t for t,s in rows if s==0],"coverage":round(100*sum(s for _,s in rows)/len(rows),1)}
def main():
    syllabus=["Cell structure and organelles","Photosynthesis light reactions","Respiration and ATP production",
              "Genetics inheritance patterns","Evolution natural selection","Ecosystem energy flow"]
    notes=("Cell structure includes organelles like nucleus and mitochondria. "
           "Photosynthesis uses light reactions in chloroplasts. Respiration produces ATP. "
           "Genetics covers inheritance of traits from parents.")
    r=gap_report(syllabus,notes)
    print(f"Coverage: {r['coverage']}%")
    for key in ("covered","partial","missing"): print(key.title()+":",r[key])
    print("Fill first:",r["missing"]+r["partial"])
if __name__=="__main__": main()
