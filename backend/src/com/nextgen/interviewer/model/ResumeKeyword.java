package com.nextgen.interviewer.model;

import jakarta.persistence.*;

@Entity
@Table(name = "resume_keywords")
public class ResumeKeyword {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String jobRole; // e.g., Software Developer

    @Column(length = 1000)
    private String mandatoryKeywords; // "java,python,spring boot,git,sql"

    public ResumeKeyword() {}

    public ResumeKeyword(String jobRole, String mandatoryKeywords) {
        this.jobRole = jobRole;
        this.mandatoryKeywords = mandatoryKeywords;
    }

    public Long getId() { return id; }
    public String getJobRole() { return jobRole; }
    public String getMandatoryKeywords() { return mandatoryKeywords; }
}
