package com.nextgen.interviewer.model;

import java.util.List;

public class SubjectTopic {
    private String topicName;
    private List<CoreQuestion> questions;

    public SubjectTopic(String topicName, List<CoreQuestion> questions) {
        this.topicName = topicName;
        this.questions = questions;
    }

    public String getTopicName() { return topicName; }
    public List<CoreQuestion> getQuestions() { return questions; }
}
