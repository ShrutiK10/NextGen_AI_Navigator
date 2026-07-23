package com.nextgen.interviewer.model;

import java.util.List;

public class CoreSubject {
    private String subjectName;
    private List<SubjectTopic> topics;

    public CoreSubject(String subjectName, List<SubjectTopic> topics) {
        this.subjectName = subjectName;
        this.topics = topics;
    }

    public String getSubjectName() { return subjectName; }
    public List<SubjectTopic> getTopics() { return topics; }
}
