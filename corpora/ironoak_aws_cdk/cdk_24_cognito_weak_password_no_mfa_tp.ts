import * as cdk from 'aws-cdk-lib';
import * as cognito from 'aws-cdk-lib/aws-cognito';
import { Construct } from 'constructs';

export class WeakCognitoPoolStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new cognito.UserPool(this, 'CustomerPool', {
      mfa: cognito.Mfa.OFF,
      passwordPolicy: {
        minLength: 6,
        requireDigits: false,
        requireSymbols: false,
        requireUppercase: false,
      },
    });
  }
}
