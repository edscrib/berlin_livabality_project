
# District Labeling — Rule-Based Approach

## 1.1 Database Review

### Kindergartens
- **Relevant Columns**:  
  - `district_id`, `district` → for district-level aggregation.  
  - `capacity` → childcare availability.  
  - `operator` → public vs. private childcare.  
  - `latitude`, `longitude` → mapping.  
- **Notes**: Provides family-related indicators (capacity, public/private split).

### Schools
- **Relevant Columns**:  
  - `district_id`, `district` → for aggregation.  
  - `school_type_de`, `school_category_en` → type of education.  
  - `ownership_en` → public vs. private ownership.  
  - `students_total`, `teachers_total` → educational resources.  
  - `startchancen_flag` → indicates participation in a support program.  
- **Notes**: Useful for education density, public/private balance, student–teacher ratio, and equity measures.

### Universities
- **Relevant Columns**:  
  - `district_id`, `district` → for aggregation.  
  - `rank_in_germany`, `rank_in_berlin_brandenburg` → prestige measures.  
  - `enrollment` → number of students, student life intensity.  
  - `founded` → historical importance.  
- **Notes**: Captures higher education presence, prestige, and historic institutions.

---

## 1.2 Initial Labels & Categories

### Categories and Labels

- **#family**
  - `#family_friendly` → districts with many kindergartens.  
  - `#childcare_accessible` → high total kindergarten capacity.  

- **#education**
  - `#education_dense` → many schools relative to population.  
  - `#student_teacher_ratio_good` → low students/teacher ratio.  
  - `#higher_education_hub` → multiple universities in district.  
  - `#student_life` → large total university enrollment.  

- **#equity**
  - `#startchancen_supported` → strong presence of special program schools.  

- **#economy**
  - `#public_schools_strong` → high proportion of public schools.  
  - `#public_childcare` → majority public kindergartens.  
  - `#private_childcare` → majority private kindergartens.  

- **#prestige**
  - `#prestigious_university` → district with high-ranking universities.  

- **#heritage**
  - `#historic_university` → universities founded before 1900.  

---

## 1.3 Data Sources per Label

- `#family_friendly` → kindergartens.district_id, kindergarten_id  
- `#childcare_accessible` → kindergartens.capacity  
- `#public_childcare` → kindergartens.operator  
- `#education_dense` → schools.district_id  
- `#student_teacher_ratio_good` → schools.students_total, schools.teachers_total  
- `#public_schools_strong` → schools.ownership_en  
- `#startchancen_supported` → schools.startchancen_flag  
- `#higher_education_hub` → universities.university_id  
- `#student_life` → universities.enrollment  
- `#prestigious_university` → universities.rank_in_germany  
- `#historic_university` → universities.founded  

---

## 1.4 Preliminary Parameter Selection (Rule Ideas)

- `#family_friendly` → number of kindergartens per district > Berlin average  
- `#childcare_accessible` → total capacity > avg_capacity + 1 SD  
- `#public_childcare` → % of kindergartens with operator = public > 60%  
- `#private_childcare` → % of kindergartens with operator = private > 60%  
- `#education_dense` → schools per 10k residents > Berlin average  
- `#student_teacher_ratio_good` → students_total / teachers_total < Berlin average  
- `#public_schools_strong` → % of public schools > 70%  
- `#startchancen_supported` → schools with startchancen_flag = true > 20%  
- `#higher_education_hub` → ≥ 2 universities in district  
- `#student_life` → total enrollment > Berlin average enrollment  
- `#prestigious_university` → rank_in_germany < 10  
- `#historic_university` → founded < 1900  

---

✅ **Day 1 Acceptance Criteria Covered:**  
- Branch `LAYERED-DISTRICT-LABELING` created.  
- `labels/rule-based` directory exists in repo.  
- Document lists:  
  - Initial set of labels.  
  - Categories they belong to.  
  - Tables/fields needed for each category.  
  - Preliminary parameter selection ideas.  
- `labels/rule-based/README.md` created with summary.  

