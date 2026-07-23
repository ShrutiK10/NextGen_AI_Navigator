package com.nextgen.interviewer.model;

import jakarta.persistence.*;

@Entity
@Table(name = "core_subject_questions")
public class CoreSubjectQuestion {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String subjectName; // Operating System, DBMS, OOPS, Computer Networks
    private String topicName;   // e.g., Process Scheduling, Normalization, etc.

    @Column(length = 500)
    private String questionText;

    private String companyTag;

    public CoreSubjectQuestion() {}

    public CoreSubjectQuestion(String subjectName, String topicName, String questionText, String companyTag) {
        this.subjectName = subjectName;
        this.topicName = topicName;
        this.questionText = questionText;
        this.companyTag = companyTag;
    }

    // Getters
    public Long getId() { return id; }
    public String getSubjectName() { return subjectName; }
    public String getTopicName() { return topicName; }
    public String getQuestionText() { return questionText; }
    public String getCompanyTag() { return companyTag; }
}
